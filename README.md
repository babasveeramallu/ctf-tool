# CTF Master Toolkit

Phase 1A scaffold for a local-first CTF toolkit (Textual + FastAPI + SQLite).

## Quickstart

1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Copy config template:
   - `copy config.yml.example config.yml` (Windows)
4. Start backend:
   - `uvicorn backend.main:app --host 127.0.0.1 --port 8765 --reload`
5. Launch TUI:
   - `python ctf.py`

## Included in this scaffold

- Global API response envelopes.
- X-Processing-Time-Ms response header middleware.
- Startup tool availability check exposed via `/api/v1/health`.
- SQLite schema at `backend/db/schema.sql`.
- Endpoint stubs under `/api/v1/*` returning 501 for unimplemented routes.
