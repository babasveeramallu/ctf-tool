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

## Excluded Password Lists

The repository intentionally excludes large password-list artifacts.

- `rockyou*.txt*`
- `realuniq.lst`
- `realhuman_phill.txt`
- `adj_noun_combo.txt`
- `adjectives_auto.txt`
- `nouns_auto.txt`
- `target_stems.txt`
- `wifi_quick_words.txt`
- `left_lm*.txt`
- `right_ntlm.txt`
- `lm_ntlm_pairs.txt`
- `wordlists/`
- `wordlists_nonrockyou/`

Place your local wordlists at the repository root or under `wordlists/` and reference them from the TUI `Wordlist(s)` field (for example: `rockyou,realuniq.lst,realhuman_phill.txt`).
