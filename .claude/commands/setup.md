---
description: First-time local setup of The DMC Caribbean site (venv, packages, .env check)
---

Set up this project to run locally on this machine. Work through these steps, reporting each result briefly.

1. Check Python is 3.10 or newer (`python --version`). If it is missing, tell the user to install it from python.org and stop.
2. Create the virtual environment if `venv/` does not exist: `python -m venv venv`.
3. Install packages: `venv/Scripts/pip install -r requirements.txt` (on macOS/Linux: `venv/bin/pip`).
4. Check `.env` exists. If it does not, copy `.env.example` to `.env` and tell the user which values they must fill in (database `PG*`, `SUPABASE_S3_*`, `MAIL_*`, `ADMIN_*`). Never print secret values; only say whether each key is set or empty.
5. Test the database connection without printing credentials:
   `venv/Scripts/python -c "from app import create_app; app=create_app(); ctx=app.app_context(); ctx.push(); from services import store; print(store.query_batch({'c': store.counts_query()}), store.last_read_error())"`
   If it fails with a timeout, the host must be the Supabase **Session pooler** (see CLAUDE.md "Known constraints"), not the IPv6-only direct host.
6. Finish by telling the user to run `/run` to start the site.
