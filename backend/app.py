"""FastAPI application for MatchMint."""
import asyncio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from backend.models.schemas import (
    FullPipelineResponse,
    MatchRequest,
    PlayerProfile,
)
from backend.services.pipeline import get_player, load_sample_data, run_pipeline

app = FastAPI(
    title="MatchMint",
    description="AI matchmaking + reward balancing engine for GameFi PvP",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "name": "MatchMint",
        "version": "1.0.0",
        "description": "AI matchmaking + reward balancing engine for GameFi PvP",
        "agents": [
            "Player Profiler (deterministic)",
            "ELO Calculator (mimo-v2.5)",
            "Reward Tuner (mimo-v2.5)",
            "Fairness Auditor (mimo-v2.5pro)",
            "Match Reporter (mimo-v2.5)",
        ],
    }


@app.get("/players", response_model=list[PlayerProfile])
async def list_players():
    data = load_sample_data()
    return [PlayerProfile(**p) for p in data["players"]]


@app.get("/players/{player_id}", response_model=PlayerProfile)
async def get_player_endpoint(player_id: str):
    try:
        return get_player(player_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/match/analyze", response_model=FullPipelineResponse)
async def analyze_match(request: MatchRequest):
    """Run the full 5-agent pipeline for a match analysis."""
    try:
        result = await run_pipeline(
            player_a_id=request.player_a_id,
            player_b_id=request.player_b_id,
            winner_id=request.player_a_id,
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/match/analyze/{winner_id}", response_model=FullPipelineResponse)
async def analyze_match_with_winner(request: MatchRequest, winner_id: str):
    """Run pipeline with explicit winner."""
    try:
        result = await run_pipeline(
            player_a_id=request.player_a_id,
            player_b_id=request.player_b_id,
            winner_id=winner_id,
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/demo")
async def demo_analysis():
    """Run a demo analysis with sample players."""
    result = await run_pipeline("player_001", "player_002", "player_001")
    return result


@app.get("/demo/smurf")
async def demo_smurf_detection():
    """Demo smurf detection scenario."""
    result = await run_pipeline("player_005", "player_006", "player_006")
    return result
