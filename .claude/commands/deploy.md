---
description: Deploy The DMC Caribbean site to Vercel (its own project, never Caribbean Incentive's)
---

Deploy this site to Vercel production. Read the "Deploy" section of CLAUDE.md first.

**Safety rules — follow all of them:**
- This site must go to its **own** Vercel project (named `dmc-caribbean`). Never deploy or push to the Caribbean Incentive project or to the GitHub repo `upadhyay02nitesh/caribbeans_Incentive`; doing so replaces another client's live site. If `git remote -v` still points there, do not push to it.
- Never print, commit or upload `.env` / `.env.vercel` contents. `.vercelignore` already excludes them from uploads.
- Confirm with the user before the final production deploy.

**Steps (Vercel CLI, no GitHub needed):**
1. `npx vercel --version` to make sure the CLI runs (needs Node.js; if missing, tell the user to install Node.js LTS from nodejs.org and stop).
2. `npx vercel whoami`. If not logged in, ask the user to run `npx vercel login` themselves in their terminal (it is interactive), then continue.
3. If `.vercel/project.json` is missing, ask the user to run `npx vercel link` themselves and, when asked, **create a new project named `dmc-caribbean`**. Afterwards read `.vercel/project.json` and check the project name is `dmc-caribbean`; if it is anything else (especially a Caribbean Incentive project), stop and tell the user.
4. Push the environment variables from `.env.vercel` to the Production environment:
   `venv/Scripts/python services/scripts/vercel_env_push.py` (add `--dry-run` first to list the variable names only). It never prints values.
5. Ask the user to confirm, then deploy: `npx vercel --prod`.
6. Check the deployment URL it prints: `/`, `/lets-connect`, `/sitemap.xml`, `/admin/login` should all return 200.
7. Domain: in the Vercel dashboard (Project → Settings → Domains) add `www.dmccaribbean.com` as the main domain and `dmccaribbean.com` redirecting to it. Then tell the user the exact records Vercel shows to set in GoDaddy (Name `@` and `www`), and to leave every MX / TXT (Zoho mail) record untouched.
