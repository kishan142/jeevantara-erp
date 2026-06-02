# Jeevantara RJ BMP ERP

This repository now includes the backend foundation and schema-first design for the Jeevantara ERP aligned with RJ BMP principles.

## Structure
- `backend/`: FastAPI service, SQLAlchemy domain models, API scaffolding, migrations, tests
- `frontend/`: placeholder for Next.js + Tailwind + PWA app

## Quick start
1. `cd backend`
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -e .[dev]`
4. `cp .env.example .env`
5. `uvicorn app.main:app --reload`

## RJ BMP Logic Embedded
- Repetitive work mapped to `checklist_tasks`
- Follow-up/escalation mapped to `fms_cases`
- IMS as central inventory via `items` + `inventory_txns`
- Kitting via `kit_definitions` + `kit_components`
- EA/MIS command center events exposed in API
