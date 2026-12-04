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

Labels for the reviewer: the reviewer account has read access only (so it can never add
`approved`), and GitHub silently drops labels it asks for. It writes `<!-- labels: a, b -->` in an
issue's body instead, and this script adds those labels, from RELAYABLE only (--reviewer <login>).
An issue labelled `correction` needs no approval; the reviewer's other issues wait for the owner.

Never approved automatically:
  - issues opened before START (the backlog stays the owner's to decide);
  - issues by anyone not trusted (anyone can open an issue on a public repository);
  - sub-issues (they are approved through their parent already);
  - issues labelled `rejected`;
  - proposals whose probe report (`prospects/<file>.md`, named in the body) is not on main yet,
    or no longer says `verdict: promising` there. The probe merges only after the reviewer finds
    nothing blocking, and a review can downgrade it; until then the proposal waits.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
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


RELAYABLE = {"follow-up", "correction", "gap", "tooling", "lean"}
LABELS_MARKER = re.compile(r"<!--\s*labels:\s*([^>]*?)\s*-->")


def relay_labels(issue: dict, reviewer: str) -> list:
    """Labels to add to an issue the reviewer account filed. That account has read access only,
    so GitHub drops the labels it asks for; it writes them in a `<!-- labels: a, b -->` line of
    the body instead, and this relays them under the owner's login. Only labels in RELAYABLE:
    never `approved`, `moonshot` or a priority."""
    author = ((issue.get("author") or {}).get("login") or "").lower()
    if not reviewer or author != reviewer.lower():
        return []
    have = {l["name"] if isinstance(l, dict) else l for l in issue.get("labels", [])}
    m = LABELS_MARKER.search(issue.get("body") or "")
    wanted = [w.strip().lower() for w in (m.group(1).split(",") if m else [])]
    return sorted({w for w in wanted if w in RELAYABLE} - have)


PROBE_RE = re.compile(r"prospects/[\w.\-]+\.md")
VERDICT_RE = re.compile(r"(?m)^verdict:\s*(\S+)")


def probe_paths(body: str) -> list:
    """The probe reports a proposal's body names (`prospects/<file>.md`)."""
    return sorted(set(PROBE_RE.findall(body or "")))


def probe_problem(path: str, text: str | None) -> str:
    """Why a proposal resting on this probe may not be approved automatically, or "" if it may.
    `text` is the probe file on main, None if it is not there. A proposal is only as good as its
    probe: the probe must have merged (so the reviewer found nothing blocking) and still say
    `promising` (a review can downgrade it)."""
    if text is None:
        return f"its probe {path} is not on main yet"
    m = VERDICT_RE.search(text)
    verdict = m.group(1).strip("`'\"").lower() if m else "missing"
    return "" if verdict == "promising" else f"its probe {path} says verdict {verdict}"


def file_on_main(path: str) -> str | None:
    r = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw",
                        f"repos/{{owner}}/{{repo}}/contents/{path}?ref=main"],
                       capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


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
    ap.add_argument("--reviewer", default="",
                    help="the reviewer account's login: relay the labels its issues ask for")
    args = ap.parse_args()
    trusted = {t.strip().lower() for t in args.trusted.split(",") if t.strip()}
    if not trusted:
        trusted = {gh("repo", "view", "--json", "owner", "--jq", ".owner.login").strip().lower()}
    now = dt.datetime.now(dt.timezone.utc)
    issues = json.loads(gh("issue", "list", "--state", "open", "--limit", "300", "--json",
                           "number,title,author,createdAt,labels,body"))
    for issue in issues:
        add = relay_labels(issue, args.reviewer)
        if add:
            print(f"#{issue['number']}: adding {', '.join(add)} for the reviewer")
            if not args.dry_run:
                gh("issue", "edit", str(issue["number"]), *[x for l in add for x in ("--add-label", l)])
        if not due(issue, now, trusted, False):
            continue                                   # cheap checks first
        if has_parent(issue["number"]):
            continue
        why = next((p for p in (probe_problem(path, file_on_main(path))
                                for path in probe_paths(issue.get("body") or "")) if p), "")
        if why:
            if args.dry_run:                  # the supervisor runs this every 5 minutes: stay quiet
                print(f"#{issue['number']}: waiting: {why}")
            continue
        print(f"#{issue['number']}: approving ({issue['title'][:60]})")
        if args.dry_run:
            continue
        gh("issue", "edit", str(issue["number"]), "--add-label", "approved")
        gh("issue", "comment", str(issue["number"]), "--body", NOTE.format(hours=WAIT_HOURS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
