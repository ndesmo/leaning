#!/usr/bin/env python3
"""Lazy approval: an issue proposed by a trusted login is approved automatically once it has been
open for WAIT_HOURS with no objection. The owner objects by adding the label `rejected` (or by
closing the issue). Moonshots, problems, follow-ups and tooling issues alike (owner's decision,
2026-11-30; VISION.md open decision 5).

Standard library only. Run by the supervisor on a maintainer node, under the owner's gh login, so
agents never add `approved` themselves; it is a deterministic rule the owner chose.

  python tools/lazy_approve.py                    # approve what is due
  python tools/lazy_approve.py --dry-run          # print only
  python tools/lazy_approve.py --trusted a,b      # trusted authors (default: the repository owner)

Never approved automatically:
  - issues opened before START (the backlog stays the owner's to decide);
  - issues by anyone not trusted (anyone can open an issue on a public repository);
  - sub-issues (they are approved through their parent already);
  - issues labelled `rejected`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys

WAIT_HOURS = 48
START = dt.datetime(2026, 11, 30, tzinfo=dt.timezone.utc)
REJECTED = "rejected"
NOTE = ("Approved automatically: open for {hours} hours without objection (lazy approval, "
        "VISION.md open decision 5). To undo, remove `approved` and add `rejected`.")


def parse_time(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def due(issue: dict, now: dt.datetime, trusted: set, has_parent: bool) -> bool:
    """True if this issue should be approved now."""
    labels = {l["name"] if isinstance(l, dict) else l for l in issue.get("labels", [])}
    author = ((issue.get("author") or {}).get("login") or "").lower()
    created = parse_time(issue["createdAt"])
    return ("approved" not in labels and REJECTED not in labels
            and author in trusted and not has_parent
            and created >= START and now - created >= dt.timedelta(hours=WAIT_HOURS))


def gh(*args: str) -> str:
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args[:2])}: {r.stderr.strip()[:300]}")
    return r.stdout


def has_parent(number: int) -> bool:
    r = subprocess.run(["gh", "api", f"repos/{{owner}}/{{repo}}/issues/{number}/parent"],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode == 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--trusted", default="", help="comma-separated logins (default: the repo owner)")
    args = ap.parse_args()
    trusted = {t.strip().lower() for t in args.trusted.split(",") if t.strip()}
    if not trusted:
        trusted = {gh("repo", "view", "--json", "owner", "--jq", ".owner.login").strip().lower()}
    now = dt.datetime.now(dt.timezone.utc)
    issues = json.loads(gh("issue", "list", "--state", "open", "--limit", "300", "--json",
                           "number,title,author,createdAt,labels"))
    for issue in issues:
        if not due(issue, now, trusted, False):
            continue                                   # cheap checks first
        if has_parent(issue["number"]):
            continue
        print(f"#{issue['number']}: approving ({issue['title'][:60]})")
        if args.dry_run:
            continue
        gh("issue", "edit", str(issue["number"]), "--add-label", "approved")
        gh("issue", "comment", str(issue["number"]), "--body", NOTE.format(hours=WAIT_HOURS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
