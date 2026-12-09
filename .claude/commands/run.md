---
description: Start The DMC Caribbean site locally and check it responds
---

Start the site locally and confirm it works.

1. If `venv/` is missing, run `/setup` first.
2. Start the server in the background: `venv/Scripts/python app.py` (macOS/Linux: `venv/bin/python app.py`). It serves http://127.0.0.1:5000.
3. Once it is up, request these and report the status codes: `/`, `/explore-our-islands/martinique`, `/lets-connect`, `/admin/login`.
4. Tell the user to open http://127.0.0.1:5000 in their browser, and that the admin is at http://127.0.0.1:5000/admin (credentials are `ADMIN_USERNAME` / `ADMIN_PASSWORD` in `.env`; do not print them).
5. Do not submit test enquiries unless the user asks: forms write to the live Supabase database and send real e-mail through Zoho.
