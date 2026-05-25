"""Tests for MatchMint pipeline and API."""
import asyncio
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.models.schemas import (
    AgentModel,
    EloResult,
    FairnessAudit,
    FullPipelineResponse,
    MatchReport,
    PlayerProfile,
    RewardResult,
)
from backend.services.pipeline import (
    agent_elo_calculator,
    agent_fairness_auditor,
    agent_match_reporter,
    agent_player_profiler,
    agent_reward_tuner,
    get_player,
    load_sample_data,
    run_pipeline,
)


# --- Test 1: Sample data loads correctly ---
def test_load_sample_data():
    data = load_sample_data()
    assert "players" in data
    assert "matches" in data
    assert "elo_config" in data
    assert "reward_config" in data
    assert len(data["players"]) == 6
    assert len(data["matches"]) == 5


# --- Test 2: Player profile retrieval ---
def test_get_player():
    player = get_player("player_001")
    assert player.username == "ShadowBlade"
    assert player.elo == 1450
    assert player.smurf_score == 0.12


def test_get_player_not_found():
    with pytest.raises(ValueError, match="not found"):
        get_player("player_999")


# --- Test 3: Player Profiler agent ---
@pytest.mark.asyncio
async def test_agent_player_profiler():
    profile, status = await agent_player_profiler("player_003")
    assert profile.username == "TokenSlayer"
    assert status.model == AgentModel.DETERMINISTIC
    assert status.tokens_used == 0


# --- Test 4: ELO Calculator agent ---
@pytest.mark.asyncio
async def test_agent_elo_calculator():
    player_a = get_player("player_001")
    player_b = get_player("player_002")
    results, status = await agent_elo_calculator(player_a, player_b, "player_001")

    assert len(results) == 2
    assert results[0].elo_change > 0  # winner gains
    assert results[1].elo_change < 0  # loser loses
    assert results[0].old_elo == 1450
    assert status.model == AgentModel.MIMO_V2_5
    assert status.tokens_used > 0

    # ELO is zero-sum (approximately, due to rounding)
    assert abs(results[0].elo_change + results[1].elo_change) <= 2


# --- Test 5: Reward Tuner agent ---
@pytest.mark.asyncio
async def test_agent_reward_tuner():
    player_a = get_player("player_001")
    player_b = get_player("player_002")
    results, status = await agent_reward_tuner(player_a, player_b, "player_001")

    assert len(results) == 2
    winner_reward = next(r for r in results if r.player_id == "player_001")
    loser_reward = next(r for r in results if r.player_id == "player_002")

    assert winner_reward.total_reward > loser_reward.total_reward
    assert winner_reward.bonus > 0
    assert loser_reward.bonus == 0
    assert not winner_reward.exploit_flag
    assert status.model == AgentModel.MIMO_V2_5


# --- Test 6: Fairness Auditor agent ---
@pytest.mark.asyncio
async def test_agent_fairness_auditor():
    player_a = get_player("player_001")
    player_b = get_player("player_002")
    elo_results = [
        EloResult(player_id="player_001", old_elo=1450, new_elo=1465, elo_change=15, expected_win_rate=0.46),
        EloResult(player_id="player_002", old_elo=1480, new_elo=1465, elo_change=-15, expected_win_rate=0.54),
    ]
    reward_results = [
        RewardResult(player_id="player_001", base_reward=30, bonus=20, total_reward=50, streak_multiplier=1.0),
        RewardResult(player_id="player_002", base_reward=30, bonus=0, total_reward=30, streak_multiplier=1.0),
    ]

    audit, status = await agent_fairness_auditor(player_a, player_b, elo_results, reward_results)

    assert 0.0 <= audit.fairness_score <= 1.0
    assert audit.elo_gap == 30
    assert not audit.smurf_alert  # neither player is a smurf
    assert status.model == AgentModel.MIMO_V2_5_PRO


# --- Test 7: Smurf detection ---
@pytest.mark.asyncio
async def test_smurf_detection():
    player_a = get_player("player_005")  # legit high-elo
    player_b = get_player("player_006")  # smurf (0.89 score)

    elo_results = [
        EloResult(player_id="player_005", old_elo=1600, new_elo=1580, elo_change=-20, expected_win_rate=0.85),
        EloResult(player_id="player_006", old_elo=1200, new_elo=1248, elo_change=48, expected_win_rate=0.15),
    ]
    reward_results = [
        RewardResult(player_id="player_005", base_reward=30, bonus=0, total_reward=30, streak_multiplier=1.0),
        RewardResult(player_id="player_006", base_reward=30, bonus=20, total_reward=50, streak_multiplier=1.0, exploit_flag=True),
    ]

    audit, status = await agent_fairness_auditor(player_a, player_b, elo_results, reward_results)

    assert audit.smurf_alert is True
    assert "smurf" in audit.recommendation.lower() or audit.fairness_score < 0.5


# --- Test 8: Full pipeline execution ---
@pytest.mark.asyncio
async def test_full_pipeline():
    result = await run_pipeline("player_001", "player_002", "player_001")

    assert isinstance(result, FullPipelineResponse)
    assert result.match_report.player_a.username == "ShadowBlade"
    assert result.match_report.player_b.username == "CryptoKnight"
    assert len(result.match_report.elo_results) == 2
    assert len(result.match_report.reward_results) == 2
    assert result.total_tokens > 0
    assert "ELO Calculator" in result.parallel_agents
    assert "Reward Tuner" in result.parallel_agents
    assert len(result.pipeline_stages) >= 5


# --- Test 9: Full pipeline with smurf scenario ---
@pytest.mark.asyncio
async def test_full_pipeline_smurf():
    result = await run_pipeline("player_005", "player_006", "player_006")

    assert result.match_report.fairness_audit.smurf_alert is True
    assert result.match_report.fairness_audit.fairness_score < 0.7


# --- Test 10: API endpoint tests ---
@pytest.mark.asyncio
async def test_api_root():
    from httpx import AsyncClient, ASGITransport
    from backend.app import app

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "MatchMint"
        assert len(data["agents"]) == 5


@pytest.mark.asyncio
async def test_api_players():
    from httpx import AsyncClient, ASGITransport
    from backend.app import app

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/players")
        assert response.status_code == 200
        players = response.json()
        assert len(players) == 6


@pytest.mark.asyncio
async def test_api_match_analyze():
    from httpx import AsyncClient, ASGITransport
    from backend.app import app

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post("/match/analyze", json={
            "player_a_id": "player_001",
            "player_b_id": "player_003",
        })
        assert response.status_code == 200
        data = response.json()
        assert "match_report" in data
        assert "pipeline_stages" in data
        assert data["total_tokens"] > 0
