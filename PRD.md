# MatchMint PRD

## 1. Product Summary
**Name:** MatchMint  
**Category:** GameFi / Multi-Agent AI  
**Tagline:** AI matchmaking and reward balancing engine for GameFi PvP  
**Primary Goal:** Build a grant-ready GameFi product that clearly proves agentic workflows powered by MiMo API.

## 2. Problem Statement
Bad matchmaking reduces retention and over-incentivized rewards encourage exploitation.

## 3. Target Users
PvP game studios, systems designers, analysts

## 4. Product Vision
MatchMint will use multiple specialized AI agents to turn fragmented game, wallet, economy, and gameplay data into actionable decisions. The product should be easy to demo, visually strong, and explainable to non-technical reviewers.

## 5. Core Use Case
Optimize match quality and reward curves to improve fairness, retention, and economy health.

## 6. Agent Architecture
- Skill Rater
- Match Fairness Analyzer
- Reward Tuner
- Smurf Detector
- Balance Reporter

### Agent Workflow
1. Deterministic collectors ingest structured game/economy/player data.
2. MiMo-powered analysis agents reason over the data in parallel where possible.
3. A synthesis/reporting agent produces final recommendations.
4. The dashboard visualizes insights, confidence, and token usage.

## 7. Functional Requirements
- Web dashboard with strong GameFi visual identity
- Backend API exposing analysis endpoints
- CLI mode for scripted analysis and batch reports
- Multi-agent orchestration with visible pipeline stages
- Mock or curated sample data for deterministic demos
- Token usage / inference usage section in UI
- Downloadable analysis summary or report panel

## 8. MVP Features
- Landing dashboard with product headline and KPIs
- One main workflow page showing agent pipeline
- Example dataset selector or input form
- Analysis result card stack with recommendations
- Tables/charts for core signals
- Activity feed showing which agent ran and what it produced
- README with architecture and demo instructions

## 9. Non-Functional Requirements
- Fast local demo startup
- Deterministic seeded sample outputs for screenshots/videos
- Clean modern UI using Next.js + Tailwind-style layout
- Python backend with clear modular agent services
- At least 8-12 tests covering API and core logic

## 10. Technical Architecture
**Frontend:** Next.js 14, TypeScript, Tailwind CSS  
**Backend:** FastAPI, Python 3.11  
**Storage:** SQLite  
**CLI:** Click  
**AI Layer:** MiMo API (`mimo-v2.5`, `mimo-v2.5pro`)  
**Pattern:** Multi-agent pipeline with parallel sub-analysis where relevant

## 11. Data Model
Suggested core entities:
- users / players / wallets
- sessions / matches / quests / items / assets
- signals / recommendations / scores
- agent runs / token usage / analysis reports

## 12. Key Metrics
- fairness score
- queue quality
- smurf detection
- reward exploit rate

## 13. MiMo API Usage Narrative
- `mimo-v2.5` handles classification, summarization, and tactical recommendations
- `mimo-v2.5pro` handles deeper strategic reasoning and scenario evaluation
- Agents should run concurrently where possible to prove multi-agent orchestration
- Estimated token consumption: ~8M/day

## 14. Demo Story
1. User opens the dashboard and selects a sample scenario
2. The system launches multiple agents with visible status cards
3. Each agent contributes partial reasoning and structured outputs
4. Final recommendations appear with metrics, charts, and confidence
5. A report panel summarizes why the recommendation matters

## 15. Acceptance Criteria
- PRD can be translated into a full-stack app quickly
- Product clearly demonstrates at least 4 agents
- UI is visually distinct and GameFi-themed
- Demo can be captured in screenshots and a 30-45 second video
- README explains architecture, token usage, and grant relevance

## 16. Build Plan
### Phase 1 — PRD and architecture
- Lock feature scope
- Define agent responsibilities
- Define sample datasets and KPIs

### Phase 2 — Backend
- Build FastAPI endpoints
- Add deterministic services and mock data
- Add MiMo-powered agent orchestration layer

### Phase 3 — Frontend
- Build landing dashboard
- Build analysis workflow and results panels
- Add charts, tables, and agent feed

### Phase 4 — Proof assets
- Generate screenshots, demo HTML, and narrated video
- Prepare grant submission assets

## 17. File/Folder Suggestion
- `frontend/` — Next.js app
- `backend/` — FastAPI app and agent services
- `cli/` — Click entrypoints
- `tests/` — API + logic tests
- `data/` — sample datasets
- `docs/` — architecture notes and screenshots

## 18. Why This Is Grant-Worthy
MatchMint is not a generic chatbot wrapper. It demonstrates a real multi-agent GameFi workflow with clear product utility, visual outputs, measurable metrics, and an explainable MiMo API integration story.
