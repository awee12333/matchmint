"""Pydantic schemas for MatchMint API."""
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class AgentModel(str, Enum):
    DETERMINISTIC = "deterministic"
    MIMO_V2_5 = "mimo-v2.5"
    MIMO_V2_5_PRO = "mimo-v2.5pro"


class PlayerProfile(BaseModel):
    id: str
    username: str
    elo: int = Field(ge=0, le=3000)
    level: int = Field(ge=1)
    win_rate: float = Field(ge=0.0, le=1.0)
    matches_played: int = Field(ge=0)
    avg_kill_death: float = Field(ge=0.0)
    wallet: str
    tokens_earned: int = Field(ge=0)
    smurf_score: float = Field(ge=0.0, le=1.0)


class MatchRequest(BaseModel):
    player_a_id: str
    player_b_id: str


class EloResult(BaseModel):
    player_id: str
    old_elo: int
    new_elo: int
    elo_change: int
    expected_win_rate: float
    model_used: AgentModel = AgentModel.MIMO_V2_5


class RewardResult(BaseModel):
    player_id: str
    base_reward: int
    bonus: int
    total_reward: int
    streak_multiplier: float
    exploit_flag: bool = False
    model_used: AgentModel = AgentModel.MIMO_V2_5


class FairnessAudit(BaseModel):
    match_id: str
    fairness_score: float = Field(ge=0.0, le=1.0)
    elo_gap: int
    recommendation: str
    smurf_alert: bool = False
    confidence: float = Field(ge=0.0, le=1.0)
    model_used: AgentModel = AgentModel.MIMO_V2_5_PRO


class MatchReport(BaseModel):
    match_id: str
    player_a: PlayerProfile
    player_b: PlayerProfile
    elo_results: list[EloResult]
    reward_results: list[RewardResult]
    fairness_audit: FairnessAudit
    summary: str
    model_used: AgentModel = AgentModel.MIMO_V2_5


class PipelineStatus(BaseModel):
    stage: str
    agent: str
    model: AgentModel
    status: str = "completed"
    tokens_used: int = 0


class FullPipelineResponse(BaseModel):
    match_report: MatchReport
    pipeline_stages: list[PipelineStatus]
    total_tokens: int
    parallel_agents: list[str]
