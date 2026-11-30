#!/usr/bin/env python3
"""Which open pull requests may be merged without the owner (roadmap 1.4), and, in trial mode,
say so on each one instead of merging.

Standard library only. Run by a scheduled GitHub Actions workflow from the main branch; it reads
pull requests through `gh` and never checks out or runs their code.

  python tools/merge_policy.py --reviewer <login>            # trial: comment "would merge"
  python tools/merge_policy.py --reviewer <login> --dry-run  # print only
  python tools/merge_policy.py --reviewer <login> --apply    # merge (only when the owner enables it)

A pull request is eligible only if all of these hold:
  - it is open, not a draft, and GitHub reports it mergeable;
  - every check on its head commit has passed (and there is at least one);
  - the reviewer identity's latest review comment is for exactly its head commit and says
    "No blocking findings" (a comment from any other account never counts);
  - it touches only ALLOWED paths (results, notes, Lean and the site), and nothing that changes
    how the factory works (.claude/, tools/, .github/, the vision and the other root files);
  - it adds nothing the bulk check refuses (tools/check_bulk.py limits).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time

# docs/ publishes to the site; the owner allowed automatic publishing on 2026-11-29.
ALLOWED = ("notes/", "search/", "prospects/", "docs/", "halfline_lt/Proofs/", "halfline_lt/HalflineLt/")
DEPLOY_WORKFLOW = "pages.yml"      # started after merges that change the site or the Lean it cites
ALLOWED_FILES = ("LEDGER.md", "PROBLEMS.md", "halfline_lt/Proofs.lean")
MARKER_RE = re.compile(r"<!-- reviewer-loop sha=([0-9a-f]{7,40}) -->")
CLEAN_RE = re.compile(r"(?i)\*\*Verdict:\s*no blocking findings")
TRIAL_MARK = "<!-- merge-policy sha={sha} -->"
PASSED = ("SUCCESS", "NEUTRAL", "SKIPPED")


def path_ok(path: str) -> bool:
    return path in ALLOWED_FILES or path.startswith(ALLOWED)


def latest_review(comments: list[dict], reviewer: str) -> dict | None:
    """The reviewer identity's most recent review comment, or None. Others never count."""
    mine = [c for c in comments
            if (c.get("author") or {}).get("login", "").lower() == reviewer.lower()
            and MARKER_RE.search(c.get("body") or "")]
    return max(mine, key=lambda c: c.get("createdAt") or "", default=None)


def reasons_not(pr: dict, reviewer: str, bulk_problems: list[str]) -> list[str]:
    """Why a pull request may not be merged without the owner; empty if it may."""
    out = []
    if pr.get("isDraft"):
        out.append("draft")
    if pr.get("mergeable") != "MERGEABLE":
        out.append(f"mergeable state is {pr.get('mergeable')}")
    checks = pr.get("statusCheckRollup") or []
    states = [(c.get("conclusion") or c.get("state") or "").upper() for c in checks]
    if not checks:
        out.append("no checks ran")
    elif any(s not in PASSED for s in states):
        out.append("checks not all passed")
    review = latest_review(pr.get("comments") or [], reviewer)
    head = pr.get("headRefOid") or ""
    if not review:
        out.append(f"no review from {reviewer}")
    else:
        sha = MARKER_RE.search(review["body"]).group(1)
        if not head.startswith(sha):
            out.append("the latest review is for an older commit")
        elif not CLEAN_RE.search(review["body"]):
            out.append("the latest review has blocking findings")
    other = [f["path"] for f in pr.get("files") or [] if not path_ok(f["path"])]
    if other:
        out.append("touches paths the owner merges: " + ", ".join(sorted(other)[:5])
                   + (" ..." if len(other) > 5 else ""))
    if not pr.get("files"):
        out.append("no files")
    out += [f"bulk: {p}" for p in bulk_problems]
    return out


def needs_deploy(pr: dict) -> bool:
    """A merge changes the site: its pages, or the Lean whose statements the popups show."""
    return any(f["path"].startswith(("docs/", "halfline_lt/")) for f in pr.get("files") or [])


def gh(*args: str) -> str:
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args[:2])}: {r.stderr.strip()[:300]}")
    return r.stdout


def settle_mergeable(pr: dict, tries: int = 4, wait: float = 5.0) -> None:
    """GitHub computes a pull request's mergeable state lazily: a list query often says UNKNOWN.
    Asking for the one pull request starts the computation; ask again until it settles."""
    for _ in range(tries):
        if pr.get("mergeable") != "UNKNOWN":
            return
        time.sleep(wait)
        pr["mergeable"] = json.loads(gh("pr", "view", str(pr["number"]), "--json",
                                        "mergeable"))["mergeable"]


def bulk_problems(number: int) -> list[str]:
    """tools/check_bulk.py on the pull request's head, run from main's copy (git data only)."""
    ref = f"refs/remotes/origin/pr/{number}"
    subprocess.run(["git", "fetch", "-q", "origin", f"+pull/{number}/head:{ref}"], check=True)
    sys.path.insert(0, "tools")
    import check_bulk
    return check_bulk.problems(check_bulk.changes("origin/main", ref))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--reviewer", required=True, help="the reviewer identity's GitHub login")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="print only")
    mode.add_argument("--apply", action="store_true", help="merge eligible pull requests")
    args = ap.parse_args()
    prs = json.loads(gh("pr", "list", "--state", "open", "--limit", "100", "--json",
                        "number,title,isDraft,mergeable,headRefOid,statusCheckRollup,files,comments"))
    deploy = False
    for pr in prs:
        try:
            settle_mergeable(pr)
        except RuntimeError:
            pass                                       # stays UNKNOWN: not eligible this run
        try:
            bulk = bulk_problems(pr["number"])
        except (subprocess.CalledProcessError, RuntimeError, ImportError) as e:
            bulk = [f"could not check ({e})"]
        why = reasons_not(pr, args.reviewer, bulk)
        head = pr["headRefOid"]
        print(f"#{pr['number']}: " + ("ELIGIBLE" if not why else "owner: " + "; ".join(why)))
        if why or args.dry_run:
            continue
        if args.apply:
            gh("pr", "merge", str(pr["number"]), "--merge", "--match-head-commit", head)
            print(f"#{pr['number']}: merged" + (" (publishes to the site)" if needs_deploy(pr) else ""))
            deploy = deploy or needs_deploy(pr)
            continue
        mark = TRIAL_MARK.format(sha=head)
        if any(mark in (c.get("body") or "") for c in pr.get("comments") or []):
            continue                                   # already said so for this commit
        gh("pr", "comment", str(pr["number"]), "--body",
           f"{mark}\nMerge policy (trial): this pull request **would merge** without the owner: "
           f"checks passed, {args.reviewer} found no blocking findings on {head[:7]}, and it "
           f"touches only paths the policy allows. Trial mode: nothing was merged.")
    if deploy:
        # Merges made with the workflow's token start no other workflow, so deploy explicitly.
        gh("workflow", "run", DEPLOY_WORKFLOW, "--ref", "main")
        print(f"started {DEPLOY_WORKFLOW}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
