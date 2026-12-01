#!/usr/bin/env python3
"""Novelty watch: which published proof page is due for a fresh novelty search.

A result can stop being new after we publish it: an AI lab's batch or a preprint can appear the
next month. So each page on the site is re-searched about weekly, by the reviewer when it has no
PR to review (`/reviewer-loop`, "Novelty watch"). Each check is logged as a comment on the open
issue titled "Novelty watch", whose first line is the marker

    <!-- novelty-watch slug=<slug> -->

This script reads those comments and prints the page whose last check is oldest, if that was more
than DAYS days ago (a page never checked comes first). Only comments by trusted logins count.

Standard library only.

  python tools/novelty_watch.py due                  # prints "due <slug> ..." or "none"
  python tools/novelty_watch.py due --trusted a,b    # trusted logins (default: the repository
                                                     # owner and the reviewer account)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

DAYS = 7
TITLE = "Novelty watch"
REVIEWER = "leaning-reviewer"
MARKER = re.compile(r"<!--\s*novelty-watch\s+slug=([a-z0-9-]+)\s*-->")
DOCS = Path(__file__).resolve().parent.parent / "docs"


def parse_time(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def pages(docs: Path = DOCS) -> list:
    """Slugs of the published proof pages: folders of docs/ with an index.html."""
    return sorted(p.name for p in docs.iterdir()
                  if p.is_dir() and p.name != "assets" and (p / "index.html").is_file())


def last_checks(comments: list, trusted: set) -> dict:
    """slug -> time of its latest check, from the watch issue's comments."""
    last = {}
    for c in comments:
        login = ((c.get("user") or {}).get("login") or "").lower()
        m = MARKER.search((c.get("body") or "").lstrip().split("\n", 1)[0])
        if login not in trusted or not m:
            continue
        when = parse_time(c["created_at"])
        if m.group(1) not in last or when > last[m.group(1)]:
            last[m.group(1)] = when
    return last


def due(slugs: list, last: dict, now: dt.datetime, days: int = DAYS):
    """The page to check now, or None. Never-checked pages first, then the oldest check."""
    never = [s for s in slugs if s not in last]
    if never:
        return never[0], None
    stale = sorted((last[s], s) for s in slugs if now - last[s] >= dt.timedelta(days=days))
    return (stale[0][1], stale[0][0]) if stale else (None, None)


def gh(*args: str) -> str:
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args[:2])}: {r.stderr.strip()[:300]}")
    return r.stdout


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["due"])
    ap.add_argument("--trusted", help="comma-separated logins whose checks count")
    a = ap.parse_args(argv)
    if a.trusted:
        trusted = {t.strip().lower() for t in a.trusted.split(",") if t.strip()}
    else:
        owner = gh("repo", "view", "--json", "owner", "-q", ".owner.login").strip()
        trusted = {owner.lower(), REVIEWER}
    issues = json.loads(gh("issue", "list", "--state", "open", "--search", f'"{TITLE}" in:title',
                           "--json", "number,title"))
    issue = next((i for i in issues if i["title"] == TITLE), None)
    if issue is None:
        print(f'none: no open issue titled "{TITLE}"; ask the owner to open one')
        return 0
    out = gh("api", "--paginate", f"repos/{{owner}}/{{repo}}/issues/{issue['number']}/comments",
             "--jq", ".[] | {user: {login: .user.login}, created_at, body}")
    comments = [json.loads(line) for line in out.splitlines() if line.strip()]
    slug, when = due(pages(), last_checks(comments, trusted), dt.datetime.now(dt.timezone.utc))
    if slug is None:
        print(f"none: every page was checked in the last {DAYS} days (issue #{issue['number']})")
    else:
        since = when.date().isoformat() if when else "never"
        print(f"due {slug} (last checked: {since}; log on issue #{issue['number']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
