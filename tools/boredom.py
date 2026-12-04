#!/usr/bin/env python3
"""Simulated boredom: how tired a worker is of each problem, computed from the public record.

Standard library only; Windows, macOS, Linux. Models are bad at noticing their own ruts, so the
number comes from code, like the prospector's draw. It is computed per worker from shared history
(pull requests and research journals), so nothing is stored and every contributor gets their own.

  python tools/boredom.py author --worker <login>      # each approved problem, ranked
  python tools/boredom.py explorer --slug <slug>       # one moonshot's journal
  python tools/boredom.py author --worker <login> --json

The model. Every unit of work on a target adds to its boredom: 1 for a unit that yielded nothing
new, less for one that did (productive work stays interesting for longer, but not forever). Each
unit's weight halves every HALF_LIFE_DAYS, so a target becomes interesting again after a rest. A
target never worked on has boredom 0, so it is the most interesting by default. At BORED or above
the target is "bored": the role's rules then prefer anything else of the same or higher priority.
A problem the owner labelled `focus` is bored only by a dry run (below), never by the score.
DRY_RUN units in a row that yielded nothing also make it bored, however the score has decayed, while
the latest of them is under HALF_LIFE_DAYS old: rest clears boredom of either kind.

Yield is read from a line `Yield: yes` or `Yield: no` (in a pull request body, or in a journal
entry). Older records without the line count as yes if merged or still open, and no if closed
without merging.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HALF_LIFE_DAYS = 5.0
BORED = 3.0
DRY_RUN = 3                         # this many recent dry units in a row is BORED, whatever the score
# A unit that yielded something new weighs less. The explorer's depth is valued more than the
# author's, so its productive passes tire it more slowly.
YIELD_WEIGHT = {"author": 0.6, "explorer": 0.3}
LOOKBACK_DAYS = 30                  # older units weigh under 2% and are not fetched
PRIORITY_RANK = {"priority:high": 0, "priority:normal": 1, "priority:low": 2}

YIELD_RE = re.compile(r"(?im)^[\s*_>-]*yield[\s*_]*:[\s*_]*(yes|no)\b")
REF_RE = re.compile(r"(?i)\b(?:closes|fixes|resolves|part of)\s+#(\d+)")
TITLE_REF_RE = re.compile(r"\(#(\d+)\)")
ENTRY_RE = re.compile(r"(?m)^###\s+(\d{4}-\d{2}-\d{2})\b[^\n]*$")


# ---------- the model ----------

def weight(yielded: bool, role: str) -> float:
    return YIELD_WEIGHT[role] if yielded else 1.0


def score(units: list[tuple[dt.datetime, bool]], role: str, now: dt.datetime) -> float:
    """Boredom from (time, yielded) units: each unit's weight, halved every HALF_LIFE_DAYS."""
    total = 0.0
    for when, yielded in units:
        age = max(0.0, (now - when).total_seconds() / 86400)
        total += weight(yielded, role) * 0.5 ** (age / HALF_LIFE_DAYS)
    return round(total, 2)


def dry_run(units: list[tuple[dt.datetime, bool]], now: dt.datetime) -> bool:
    """True if the latest DRY_RUN units, in time order, all yielded nothing, and the latest of them
    is under HALF_LIFE_DAYS old (so a rest clears it)."""
    last = sorted(units, key=lambda u: u[0])[-DRY_RUN:]
    return (len(last) == DRY_RUN and not any(y for _, y in last)
            and (now - last[-1][0]).total_seconds() < HALF_LIFE_DAYS * 86400)


def is_bored(units: list[tuple[dt.datetime, bool]], role: str, now: dt.datetime,
             focus: bool = False) -> bool:
    """A `focus` problem (the owner chose it) is bored only by a dry run: the score, which also
    grows with productive work, does not park it. Its "Stop when" still does."""
    return (not focus and score(units, role, now) >= BORED) or dry_run(units, now)


def parse_yield(text: str) -> bool | None:
    m = YIELD_RE.search(text or "")
    return None if not m else m.group(1).lower() == "yes"


def pr_yield(pr: dict) -> bool:
    y = parse_yield(pr.get("body") or "")
    if y is not None:
        return y
    return pr.get("state") != "CLOSED"     # MERGED or OPEN count as yes; closed unmerged as no


def pr_refs(pr: dict) -> list[int]:
    """Issue numbers a pull request works on: `Closes`/`Part of #n` in its body, else `(#n)` in
    its title."""
    refs = [int(n) for n in REF_RE.findall(pr.get("body") or "")]
    return refs or [int(n) for n in TITLE_REF_RE.findall(pr.get("title") or "")]


def is_author_branch(branch: str, worker: str) -> bool:
    prefix = f"agent/{worker.lower()}/"
    return branch.lower().startswith(prefix) and not branch.lower().startswith(prefix + "lean-")


def author_units(prs: list[dict], worker: str, problem_of) -> dict:
    """{problem number: [(time, yielded)]} from a worker's pull requests. `problem_of(n)` maps an
    issue number to its top-level problem's number, or None."""
    out = {}
    for pr in prs:
        if not is_author_branch(pr.get("headRefName") or "", worker):
            continue
        problems = {p for p in (problem_of(n) for n in pr_refs(pr)) if p is not None}
        when = parse_time(pr.get("createdAt"))
        for p in problems:
            out.setdefault(p, []).append((when, pr_yield(pr)))
    return out


def journal_units(text: str) -> list[tuple[dt.datetime, bool]]:
    """(date, yielded) for each dated entry of a research journal (`### YYYY-MM-DD: ...`). An entry
    without a `Yield:` line counts as no: the journal predates the rule, or the pass forgot it."""
    heads = list(ENTRY_RE.finditer(text or ""))
    out = []
    for i, m in enumerate(heads):
        body = text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        day = dt.datetime.fromisoformat(m.group(1)).replace(hour=12, tzinfo=dt.timezone.utc)
        out.append((day, bool(parse_yield(body))))
    return out


def rank(problems: list[dict], units: dict, role: str, now: dt.datetime) -> list[dict]:
    """Each problem with its boredom, in the order a role should consider them: by priority, then
    not bored before bored, then least bored, then oldest."""
    rows = []
    for p in problems:
        labels = [l["name"] if isinstance(l, dict) else l for l in p.get("labels", [])]
        pri = min((PRIORITY_RANK[l] for l in labels if l in PRIORITY_RANK), default=1)
        u = units.get(p["number"], [])
        focus = "focus" in labels
        rows.append({"number": p["number"], "title": p.get("title", ""), "priority": pri,
                     "units": len(u), "boredom": score(u, role, now), "focus": focus,
                     "bored": is_bored(u, role, now, focus)})
    return sorted(rows, key=lambda r: (r["priority"], r["bored"], r["boredom"], r["number"]))


# ---------- reading GitHub and git ----------

def parse_time(s: str | None) -> dt.datetime:
    if not s:
        return dt.datetime.now(dt.timezone.utc)
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def run(*cmd: str) -> str:
    r = subprocess.run(list(cmd), cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode:
        raise RuntimeError(f"{' '.join(cmd[:3])} failed: {r.stderr.strip()[:300]}")
    return r.stdout


def gh_json(*args: str):
    return json.loads(run("gh", *args) or "null")


def make_problem_of():
    """issue number -> its top-level `problem` issue (walking sub-issue parents), cached."""
    cache: dict[int, int | None] = {}

    def problem_of(n: int, depth: int = 0) -> int | None:
        if n in cache:
            return cache[n]
        result = None
        try:
            issue = gh_json("api", f"repos/{{owner}}/{{repo}}/issues/{n}")
            labels = {l["name"] for l in issue.get("labels", [])}
            if "pull_request" not in issue:
                try:
                    parent = gh_json("api", f"repos/{{owner}}/{{repo}}/issues/{n}/parent")
                except RuntimeError:
                    parent = None          # 404: no parent
                if parent and depth < 5:
                    result = problem_of(parent["number"], depth + 1)
                elif "problem" in labels:
                    result = n
        except RuntimeError:
            result = None
        cache[n] = result
        return result

    return problem_of


def author_report(worker: str, now: dt.datetime) -> list[dict]:
    since = (now - dt.timedelta(days=LOOKBACK_DAYS)).date().isoformat()
    prs = gh_json("pr", "list", "--state", "all", "--author", worker, "--limit", "300",
                  "--search", f"created:>={since}",
                  "--json", "number,title,headRefName,body,state,createdAt")
    problems = gh_json("issue", "list", "--state", "open", "--label", "approved", "--label",
                       "problem", "--limit", "200", "--json", "number,title,labels")
    problems = [p for p in problems
                if not {"moonshot", "lean"} & {l["name"] for l in p["labels"]}]
    return rank(problems, author_units(prs, worker, make_problem_of()), "author", now)


def explorer_report(slug: str, now: dt.datetime, focus: bool = False) -> dict:
    if not re.fullmatch(r"[a-z0-9-]{1,80}", slug):
        sys.exit("--slug: lower-case letters, digits and hyphens")
    try:
        # Into its own remote-tracking ref: a bare fetch would overwrite FETCH_HEAD, which other
        # steps in the same worktree (the reviewer's checkout) rely on.
        run("git", "fetch", "-q", "origin", f"+explore/{slug}:refs/remotes/origin/explore/{slug}")
        text = run("git", "show", f"origin/explore/{slug}:notes/{slug}.md")
    except RuntimeError:
        sys.exit(f"no journal: origin/explore/{slug} has no notes/{slug}.md")
    units = journal_units(text)
    b = score(units, "explorer", now)
    recent = [y for _, y in units[-5:]]
    return {"slug": slug, "entries": len(units), "boredom": b, "bored": is_bored(units, "explorer", now, focus),
            "last_yields": ["yes" if y else "no" for y in recent]}


# ---------- commands ----------

def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="role", required=True)
    a = sub.add_parser("author", help="boredom with each approved problem")
    a.add_argument("--worker", required=True, help="your GitHub login")
    e = sub.add_parser("explorer", help="boredom with one moonshot")
    e.add_argument("--slug", required=True)
    e.add_argument("--focus", action="store_true",
                   help="the moonshot is labelled `focus`: only a dry run makes it bored")
    for p in (a, e):
        p.add_argument("--json", action="store_true")
    args = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    if args.role == "author":
        rows = author_report(args.worker, now)
        if args.json:
            json.dump(rows, sys.stdout, indent=1)
            return 0
        print(f"boredom of {args.worker} (bored at {BORED}; half-life {HALF_LIFE_DAYS:g} days)")
        for r in rows:
            mark = "BORED" if r["bored"] else ("focus" if r["focus"] else "")
            print(f"  #{r['number']:<4} {['high', 'normal', 'low'][r['priority']]:6} "
                  f"{r['boredom']:5.2f} {r['units']:3} units {mark:5}  {r['title'][:70]}")
        return 0
    r = explorer_report(args.slug, now, args.focus)
    if args.json:
        json.dump(r, sys.stdout, indent=1)
        return 0
    print(f"{r['slug']}: boredom {r['boredom']:.2f} over {r['entries']} journal entries"
          f"{' (BORED)' if r['bored'] else ''}; last yields {', '.join(r['last_yields']) or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
