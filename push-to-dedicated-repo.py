#!/usr/bin/env python3
"""Publish RentalDepositJudge to the ROOT of dedicated repo
Pras454/rental-deposit-judge via the GitHub Contents API.

Prerequisite: that public repo must already exist. The registered
custom.github fine-grained PAT (Contents + Pull requests write,
Metadata read-only) cannot create it: POST /user/repos returned
403 "Resource not accessible by personal access token" on
16 Dec 2026. Create the empty public repo first via the GitHub
web UI (owner Pras454, name rental-deposit-judge, Public; README
initialisation optional), then run this script once:

    python3 ~/workspace/genlayer/builder4/push-to-dedicated-repo.py

It preflights the repo (must exist and be public), pushes the
default file list to the repo root, and verifies the root listing.
Pass file paths as arguments to push only those (e.g. after editing
SUBMISSION.md evidence #1, re-push just that file):

    python3 ~/workspace/genlayer/builder4/push-to-dedicated-repo.py SUBMISSION.md

Uses the registered custom.github connector helper; no token here.
Excluded on purpose: node_modules/, deploy-receipt.json (gitignored),
.push-body.json (temp)."""
import base64, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
GH = str(Path.home() / "workspace/custom-connectors/custom.github/bin/gh.py")
REPO = "Pras454/rental-deposit-judge"
DEFAULT = ["README.md", "SUBMISSION.md", ".gitignore", "package.json",
           "package-lock.json", "client.mjs", "deploy.mjs", "test.mjs",
           "test-output.txt", "deploy-output.txt", "contract-address.txt",
           "push-to-github.py", "push-to-dedicated-repo.py",
           "contracts/rental_deposit_judge.py",
           "evidence/agreement.json", "evidence/inspection-clean.json",
           "evidence/inspection-minor.json", "evidence/inspection-major.json"]

def gh(method, path, body=None):
    cmd = [GH, method, path]
    if body is not None:
        tmp = ROOT / ".push-body.json"
        tmp.write_text(json.dumps(body))
        cmd.append("@" + str(tmp))
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(method, path, "FAILED", r.stderr.strip()[:300])
        return None
    return json.loads(r.stdout) if r.stdout.strip() else {}

def main():
    repo = gh("GET", f"/repos/{REPO}")
    if not repo:
        print(f"STOP: {REPO} belum ada / tidak terbaca. Buat repo publik "
              "kosong itu dulu via web UI GitHub, lalu jalankan ulang script ini.")
        return 1
    if repo.get("private"):
        print(f"STOP: {REPO} private; evidence Portal harus publik.")
        return 1
    print("repo ok:", repo.get("html_url"), "default_branch:",
          repo.get("default_branch"))
    failed = []
    for rel in (sys.argv[1:] or DEFAULT):
        data = (ROOT / rel).read_bytes()
        body = {"message": f"Add {rel}",
                "content": base64.b64encode(data).decode()}
        path = f"/repos/{REPO}/contents/{rel}"
        existing = gh("GET", path)
        if existing and "sha" in existing:
            body["sha"] = existing["sha"]
        out = gh("PUT", path, body)
        print(rel, "->", "ok" if out else "FAILED")
        if not out:
            failed.append(rel)
    listing = gh("GET", f"/repos/{REPO}/contents")
    if isinstance(listing, list):
        print("root:", sorted(e["name"] for e in listing))
    if failed:
        print("FAILED files:", failed)
        return 1
    print("done: https://github.com/Pras454/rental-deposit-judge")
    return 0

if __name__ == "__main__":
    sys.exit(main())
