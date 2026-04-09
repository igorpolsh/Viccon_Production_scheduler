# Viccon Production Scheduler

Local-first operations scheduler scaffold built for deterministic, rule-based planning with manual override.

## Monorepo Layout

- `backend/` — FastAPI + SQLAlchemy + SQLite domain/API scaffold.
- `frontend/` — React + Vite + TypeScript local planning UI scaffold.

## Current Implemented Scope

This commit delivers an end-to-end **Milestone 1 + 2 base**, plus starter rule services for Milestone 4:

- Backend app shell, config, SQLite bootstrapping.
- Core table models aligned with the requested V1 schema.
- Seed data for service categories, finish types, surface conditions, teams, weather rules, products, and capability dossiers.
- Rule helpers for duration and material estimation formulas.
- Deterministic scheduling suggestion service (simple round-robin placeholder).
- API endpoints for health, jobs list/detail, and schedule suggestions.
- Frontend app shell with jobs table fetching `/api/jobs`.

## Backend Run

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e .[dev]
uvicorn app.main:app --reload
```

## Backend Test

```bash
cd backend
pytest
```

## Frontend Run

```bash
cd frontend
npm install
npm run dev
```

## Next Recommended Milestones

1. JobProgress adapter + sync orchestration with mapping config.
2. Phase template expansion service that materializes `job_phases` from category/finish rules.
3. Proper candidate generation and weighted scoring from table-configurable rule weights.
4. Drag-drop schedule board + lock/unlock mutation APIs and audit trail.
