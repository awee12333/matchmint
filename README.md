# MatchMint

**AI Matchmaking + Reward Balancing Engine for GameFi PvP**

MatchMint uses a 5-agent pipeline powered by MiMo API to optimize match quality, balance rewards, detect smurfs, and generate actionable reports for PvP game studios.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     MatchMint Pipeline                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐                                           │
│  │ Player Profiler   │  (deterministic)                         │
│  │ Load & validate   │                                          │
│  └────────┬─────────┘                                           │
│           │                                                      │
│           ▼                                                      │
│  ┌──────────────────────────────────────┐                       │
│  │     asyncio.gather() — PARALLEL      │                       │
│  │  ┌────────────────┐ ┌─────────────┐  │                      │
│  │  │ ELO Calculator │ │ Reward Tuner│  │                      │
│  │  │  (mimo-v2.5)   │ │ (mimo-v2.5) │  │                      │
│  │  └────────────────┘ └─────────────┘  │                      │
│  └──────────────────┬───────────────────┘                       │
│                     │                                            │
│                     ▼                                            │
│  ┌──────────────────────┐                                       │
│  │  Fairness Auditor    │  (mimo-v2.5pro)                       │
│  │  Smurf detection +   │                                       │
│  │  quality scoring      │                                      │
│  └──────────┬───────────┘                                       │
│             │                                                    │
│             ▼                                                    │
│  ┌──────────────────────┐                                       │
│  │  Match Reporter      │  (mimo-v2.5)                          │
│  │  Final synthesis     │                                       │
│  └──────────────────────┘                                       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Agent Details

| Agent | Model | Role | Tokens/Call |
|-------|-------|------|-------------|
| Player Profiler | deterministic | Load and validate player data | 0 |
| ELO Calculator | mimo-v2.5 | Dynamic ELO with adaptive K-factor | ~1,250 |
| Reward Tuner | mimo-v2.5 | Balance rewards, detect exploits | ~1,100 |
| Fairness Auditor | mimo-v2.5pro | Deep fairness analysis, smurf detection | ~2,200 |
| Match Reporter | mimo-v2.5 | Synthesize final report | ~950 |

**Total per analysis: ~5,500 tokens**
**Estimated daily usage: ~8M tokens** (at 1,450 analyses/day)

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run API server
uvicorn backend.app:app --reload --port 8000

# Run CLI demo
python -m cli.main demo

# Run tests
pytest tests/ -v

# Analyze a specific match
python -m cli.main match player_001 player_002 --winner player_001
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | API info and agent list |
| GET | `/players` | List all players |
| GET | `/players/{id}` | Get player profile |
| POST | `/match/analyze` | Run full 5-agent pipeline |
| GET | `/demo` | Demo with fair match |
| GET | `/demo/smurf` | Demo smurf detection |

## Project Structure

```
matchmint/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── models/
│   │   └── schemas.py      # Pydantic models
│   └── services/
│       └── pipeline.py     # 5-agent pipeline with asyncio.gather()
├── cli/
│   └── main.py             # Click CLI (match/report/demo)
├── tests/
│   └── test_pipeline.py    # 12 tests covering all agents + API
├── data/
│   └── sample_data.json    # Player/match/ELO/reward data
├── frontend/               # Next.js scaffold (optional)
├── demo.html               # Static GameFi dashboard
├── requirements.txt
├── PRD.md
└── README.md
```

## Key Features

- **Multi-agent orchestration**: 5 specialized agents with clear responsibilities
- **Parallel execution**: ELO Calculator and Reward Tuner run concurrently via `asyncio.gather()`
- **Smurf detection**: Behavioral analysis flags suspicious accounts (high win rate + low level)
- **Exploit prevention**: Reward system flags accounts exceeding exploit thresholds
- **Fairness scoring**: Composite metric from ELO gap, level difference, and K/D ratio
- **Deterministic demos**: Mock MiMo responses for reproducible screenshots and videos

## MiMo API Integration Narrative

MatchMint demonstrates real multi-agent GameFi utility:

1. **mimo-v2.5** handles tactical computation — ELO adjustments, reward calculations, and report synthesis. These agents run in parallel where data dependencies allow.

2. **mimo-v2.5pro** powers the Fairness Auditor — the most complex reasoning task requiring cross-referencing ELO results, reward distributions, and behavioral signals to produce nuanced recommendations.

3. **Parallel execution** via `asyncio.gather()` proves that MiMo agents can operate concurrently, reducing latency and demonstrating production-ready orchestration patterns.

4. **Token efficiency**: ~5,500 tokens per analysis with clear attribution per agent, enabling cost monitoring and optimization.

## Grant Relevance

MatchMint is not a chatbot wrapper. It demonstrates:
- A real product with measurable GameFi utility
- Multi-agent orchestration with visible pipeline stages
- Parallel MiMo API usage proving concurrent agent workflows
- Clear token consumption metrics (~8M/day projected)
- Visual outputs suitable for demo videos and grant submissions
- Smurf detection and exploit prevention — real problems in GameFi

## Demo Dashboard

Open `demo.html` in a browser for a static dark-themed GameFi dashboard showing:
- KPI cards (fairness, matches, smurfs, tokens)
- Pipeline visualization with parallel agent grouping
- Match analysis cards with ELO changes
- Fairness meters and reward distributions
- Agent activity feed with model attribution
- Token usage breakdown per agent

## Testing

```bash
pytest tests/ -v
```

Tests cover:
- Sample data loading and validation
- Player profile retrieval (success + error)
- Each agent individually (profiler, ELO, reward, fairness, reporter)
- Smurf detection scenarios
- Full pipeline end-to-end
- API endpoints (root, players, match analysis)
