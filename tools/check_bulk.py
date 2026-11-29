#!/usr/bin/env python3
"""Refuse pull requests that would bloat the repository: too many files, too many bytes, or files
that are never committed (logs, temporary files, binaries).

Standard library only; Windows, macOS, Linux. Every clone and every agent worktree carries what
main holds, so search output stays out of git: commit code, reproduction commands, the certificates
a claim cites, and summaries.

  python tools/check_bulk.py                     # this branch against origin/main
  python tools/check_bulk.py --base <ref>        # against another base
  python tools/check_bulk.py --hook              # as a Claude Code PreToolUse hook (see below)

As a hook it reads the tool call from stdin, acts only on `git push`, and blocks the push (exit 2,
the reason on stderr) if the branch breaks a limit. The hook in .claude/settings.json runs the copy
of this file on origin/main, never the branch's, so a branch cannot weaken its own check.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path



def _repo() -> Path:
    """The repository being checked: the one containing the current folder. The hook and CI run a
    copy of this file taken from main (from stdin or a temporary path), so the file's own location
    says nothing."""
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return Path(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else Path.cwd()


REPO = _repo()
MAX_FILES = 300                       # files added by one pull request
MAX_TOTAL = 5 * 1024 * 1024           # bytes added or grown by one pull request
MAX_FILE = 1024 * 1024                # bytes in any one added or changed file
NEVER_EXT = {".log", ".pyc", ".pyo", ".o", ".obj", ".exe", ".dll", ".so", ".dylib", ".class",
             ".tmp", ".swp"}
NEVER_DIR = re.compile(r"(?i)^(tmp|temp)([_-].*)?$|^__pycache__$|^\.ipynb_checkpoints$")
EXEMPT = ("halfline_lt/.lake/",)      # never committed anyway (gitignored)


def problems(changes: list[tuple[str, str, int, int]]) -> list[str]:
    """What is wrong with a branch's changes, as (status, path, old size, new size) with status A
    (added), M (modified) or D (deleted). An empty list means within the limits."""
    out = []
    added = [c for c in changes if c[0] == "A"]
    grown = sum(max(0, new - old) for status, _, old, new in changes if status in "AM")
    if len(added) > MAX_FILES:
        out.append(f"adds {len(added)} files (limit {MAX_FILES})")
    if grown > MAX_TOTAL:
        out.append(f"adds {grown / 2**20:.1f} MB (limit {MAX_TOTAL / 2**20:.0f} MB)")
    for status, path, _, new in changes:
        if status not in "AM" or path.startswith(EXEMPT):
            continue
        parts = path.split("/")
        if new > MAX_FILE:
            out.append(f"{path}: {new / 2**20:.1f} MB (limit {MAX_FILE / 2**20:.0f} MB per file)")
        if Path(path).suffix.lower() in NEVER_EXT:
            out.append(f"{path}: {Path(path).suffix} files are never committed")
        if any(NEVER_DIR.match(p) for p in parts[:-1]):
            out.append(f"{path}: in a temporary folder")
    return out


def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {r.stderr.strip()[:200]}")
    return r.stdout


def sizes(ref: str, paths: list[str]) -> dict:
    """{path: size in bytes} of blobs at a ref."""
    out = {}
    for i in range(0, len(paths), 200):
        for line in git("ls-tree", "-l", ref, "--", *paths[i:i + 200]).splitlines():
            meta, _, path = line.partition("\t")
            size = meta.split()[-1]
            out[path] = int(size) if size.isdigit() else 0
    return out


def changes(base: str, head: str = "HEAD") -> list[tuple[str, str, int, int]]:
    """The branch's net changes since it left base (three-dot diff), with sizes."""
    rows = []
    for line in git("diff", "--name-status", "--no-renames", f"{base}...{head}").splitlines():
        status, _, path = line.partition("\t")
        rows.append((status[:1], path))
    merge_base = git("merge-base", base, head).strip()
    old = sizes(merge_base, [p for s, p in rows if s == "M"])
    new = sizes(head, [p for s, p in rows if s in "AM"])
    return [(s, p, old.get(p, 0), new.get(p, 0)) for s, p in rows]


def report(base: str) -> list[str]:
    return problems(changes(base))


def is_push(command: str) -> bool:
    return bool(re.search(r"(^|[;&|\s])git(\s+-C\s+\S+)?\s+push\b", command or ""))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--hook", action="store_true", help="run as a Claude Code PreToolUse hook")
    args = ap.parse_args()
    if args.hook:
        try:
            call = json.load(sys.stdin)
        except ValueError:
            return 0
        if not is_push((call.get("tool_input") or {}).get("command", "")):
            return 0
    try:
        found = report(args.base)
    except RuntimeError as e:
        print(f"check_bulk: could not check ({e})", file=sys.stderr)
        return 0 if args.hook else 1      # never block a push on a broken check; CI still runs it
    if not found:
        if not args.hook:
            print("check_bulk: within the limits")
        return 0
    msg = ("check_bulk: this branch would bloat the repository. Commit code, reproduction "
           "commands, the certificates a claim cites, and summaries; keep other search output out "
           "of git (see .claude/skills/prove/SKILL.md). Remove the files in a new commit, then "
           "push again.\n" + "\n".join(f"  - {p}" for p in found[:30])
           + (f"\n  ... and {len(found) - 30} more" if len(found) > 30 else ""))
    print(msg, file=sys.stderr if args.hook else sys.stdout)
    return 2 if args.hook else 1


if __name__ == "__main__":
    sys.exit(main())
