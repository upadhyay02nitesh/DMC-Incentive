"""Push every variable in .env.vercel to the linked Vercel project in one go.

    python services/scripts/vercel_env_push.py            # Production
    python services/scripts/vercel_env_push.py --dry-run  # list names only
    python services/scripts/vercel_env_push.py --env preview

Needs the Vercel CLI (`npx vercel`), a login (`npx vercel login`) and a linked
project (`npx vercel link`, project `dmc-caribbean`). Values are sent on stdin
and never printed. A variable that already exists is replaced.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def read_env(path):
    values = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            if value.strip():
                values[key.strip()] = value.strip()
    return values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default="production", choices=("production", "preview", "development"))
    parser.add_argument("--file", default=os.path.join(ROOT, ".env.vercel"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    project_file = os.path.join(ROOT, ".vercel", "project.json")
    if not os.path.exists(project_file):
        sys.exit("Not linked: run `npx vercel link` and create the project `dmc-caribbean` first.")
    with open(project_file, encoding="utf-8") as fh:
        name = json.load(fh).get("projectName", "")
    if name and "dmc" not in name.lower():
        sys.exit(f"Linked to '{name}', not the DMC Caribbean project. Re-link before pushing secrets.")

    values = read_env(args.file)
    print(f"{len(values)} variables -> {args.env} ({name or 'linked project'})")
    if args.dry_run:
        for key in values:
            print("  ", key)
        return

    npx = shutil.which("npx") or shutil.which("npx.cmd")
    if not npx:
        sys.exit("npx not found: install Node.js LTS from nodejs.org.")
    for key, value in values.items():
        # Remove first so a re-run replaces the value instead of failing on a duplicate.
        subprocess.run([npx, "vercel", "env", "rm", key, args.env, "--yes"], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        result = subprocess.run([npx, "vercel", "env", "add", key, args.env], cwd=ROOT, input=value + "\n",
                                text=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        print(f"  {'ok    ' if result.returncode == 0 else 'FAILED'} {key}")
        if result.returncode != 0:
            print("        ", (result.stderr or "").strip().splitlines()[-1:] or "")


if __name__ == "__main__":
    main()
