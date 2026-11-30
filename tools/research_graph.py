#!/usr/bin/env python3
"""The research graph of probes: validate probe files, draw where to prospect next, print the map.

Standard library only; Windows, macOS, Linux. A probe is one file, `prospects/<id>.md`, with a
header of `key: value` lines. The graph is built from files, never from a database:

  python tools/research_graph.py check                 # validate every probe file in the working tree
  python tools/research_graph.py draw --worker <login> # where this worker should prospect next
  python tools/research_graph.py map                   # a summary of the territory covered (Markdown)
  python tools/research_graph.py graph                 # nodes and edges as JSON

Trust. Other people's probes count only once they are merged: `draw`, `map` and `graph` read the
main branch (`--main-ref`, default origin/main), plus the calling worker's own unmerged probes.
Every header field is checked against a fixed form, and only checked fields are ever printed, so
the text one worker's agent reads from another's probe is short, validated and reviewed. The seed
is checked against the worker and the minute of the draw. Nothing checks that the areas match the
seed, because that would need the graph as it was at that minute; taking the draw as given rests on
`/prospector-loop`, not on this tool.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import random
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DIR = "prospects"
AREAS_FILE = f"{DIR}/areas.json"
MAX_BYTES = 20_000                  # one probe file
BRIDGE_ONE_IN = 3                   # one draw in three asks for a bridge between two areas
VERDICTS = ("promising", "dead", "known", "unclear")
KINDS = ("single", "bridge")
MODES = ("invent", "scout")        # invent a question, or find a recognised open one (default invent)
OPTIONAL = {"mode": "invent"}      # header fields that may be left out, with their default
MIN_MOONSHOTS = 2                  # scout while fewer approved moonshots than this are open
SCOUT_EVERY_DAYS = 7               # and at least this often
FIELDS = ("id", "date", "worker", "model", "areas", "kind", "drawn_at", "seed", "verdict", "question",
          "inspired_by", "led_to")
SECTIONS = ("## Question", "## Triage", "## Evidence", "## Verdict")
ID_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-[a-z0-9-]{3,80}")
WORKER_RE = re.compile(r"[A-Za-z0-9-]{1,39}")          # a GitHub login
MODEL_RE = re.compile(r"claude-[a-z0-9-]{1,40}")
SEED_RE = re.compile(r"[0-9a-f]{16}")
DRAWN_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}")   # a UTC minute
REF_RE = re.compile(r"[a-z0-9-]{1,100}")               # another probe's id, or a result's slug
ISSUE_RE = re.compile(r"#[0-9]{1,7}")
# A question is one plain sentence, the only free text of a probe that other workers' agents are
# shown. So it is checked against an allow-list, not a block-list: letters (Latin and Greek),
# digits, spaces, plain punctuation (brackets included, for intervals) and mathematical symbols.
# @ # _ ~ ! * & $ % ` { } | \ are refused, and so are schemes, `](`, `GH-<n>` and hex strings of
# seven or more characters that mix digits and letters, so there are no links, mentions, issue
# references or markup. (All-digit or all-letter hex runs can still autolink to a commit of this
# repository; the README says so.) Comparisons need spaces (`n < k`), so `<` and `>`
# can never form a tag.
QUESTION_CHARS = re.compile(r"[A-Za-z0-9 .,;:?'\"()\[\]+\-=/^<>"
                            r"\u00b1\u00b7\u00d7\u00f7\u00c0-\u024f\u0370-\u03ff"
                            r"\u2010-\u2014\u2018-\u201d\u2070-\u209f\u2190-\u21ff\u2200-\u22ff]+")
QUESTION_BAD = (
    (re.compile(r"(?i)www\.|[a-z][a-z0-9+.-]*:\S"), "no link or scheme (write `f: X`, not `f:X`)"),
    (re.compile(r"<\S|\S>"), "put spaces around < and >"),
    (re.compile(r"\]\("), "no link"),
    (re.compile(r"(?i)\bgh-[0-9]"), "no issue reference (GitHub links GH-<n>)"),
    (re.compile(r"(?i)\b(?=[0-9a-f]*[0-9])(?=[0-9a-f]*[a-f])[0-9a-f]{7,}\b"),
     "no commit reference (hex strings of 7 or more characters mixing digits and letters)"),
    (re.compile(r"[.?;](?=\s)"), "one sentence: no . ? or ; before the end"),
)


# ---------- areas ----------

def load_areas(text: str) -> dict:
    """{code: {"name", "check", "prior", "excluded"}} from areas.json."""
    out = {}
    for a in json.loads(text)["areas"]:
        out[a["code"]] = {"name": a["name"], "check": float(a.get("check", 0)),
                          "prior": int(a.get("prior", 0)), "excluded": bool(a.get("excluded"))}
    return out


# ---------- one probe file ----------

def parse(text: str) -> tuple[dict, str]:
    """(header fields, body). Raises ValueError if there is no header."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("no header: the file must start with a line `---`")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("the header is not closed by a line `---`") from None
    fields = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"header line is not `key: value`: {line[:60]!r}")
        if key.strip() in fields:
            raise ValueError(f"header field given twice: {key.strip()}")
        fields[key.strip()] = value.strip()
    return fields, "\n".join(lines[end + 1:])


def split_list(value: str) -> list[str]:
    return [v.strip() for v in value.split(",") if v.strip()]


def validate(name: str, text: str, areas: dict) -> list[str]:
    """Problems with one probe file (its base name and content); an empty list if it is valid."""
    if len(text.encode("utf-8")) > MAX_BYTES:
        return [f"larger than {MAX_BYTES} bytes"]
    try:
        f, body = parse(text)
    except ValueError as e:
        return [str(e)]
    errs = [f"unknown header field: {k}" for k in f if k not in FIELDS and k not in OPTIONAL]
    errs += [f"missing header field: {k}" for k in FIELDS if k not in f]
    if errs:
        return errs

    def need(ok: bool, msg: str) -> None:
        if not ok:
            errs.append(msg)

    stem = name[:-3] if name.endswith(".md") else name
    need(bool(ID_RE.fullmatch(f["id"])), "id: use <date>-<worker>-<slug> in lower case")
    need(f["id"] == stem, f"id: must equal the file name ({stem})")
    try:
        dt.date.fromisoformat(f["date"])
    except ValueError:
        errs.append("date: use YYYY-MM-DD")
    need(bool(WORKER_RE.fullmatch(f["worker"])), "worker: a GitHub login")
    need(f["id"].startswith(f"{f['date']}-{f['worker'].lower()}-"),
         "id: must start with the date and the worker, <date>-<worker>-")
    need(bool(MODEL_RE.fullmatch(f["model"])), "model: a model id such as claude-opus-5-5")
    codes = split_list(f["areas"])
    need(1 <= len(codes) <= 2 and len(set(codes)) == len(codes), "areas: one or two different codes")
    for c in codes:
        if c not in areas:
            errs.append(f"areas: unknown code {c[:10]!r} (see {AREAS_FILE})")
        elif areas[c]["excluded"]:
            errs.append(f"areas: code {c} is excluded from prospecting")
    need(f["kind"] in KINDS, f"kind: one of {', '.join(KINDS)}")
    need(f.get("mode", OPTIONAL["mode"]) in MODES, f"mode: one of {', '.join(MODES)}")
    need((f["kind"] == "bridge") == (len(codes) == 2), "kind: `bridge` means exactly two areas")
    need(bool(DRAWN_RE.fullmatch(f["drawn_at"])) and f["drawn_at"][:10] == f["date"],
         "drawn_at: the UTC minute `draw` printed, on the probe's date")
    need(bool(SEED_RE.fullmatch(f["seed"])) and f["seed"] == make_seed(f["worker"], f["drawn_at"]),
         "seed: must be the seed `draw` printed for this worker and drawn_at")
    need(f["verdict"] in VERDICTS, f"verdict: one of {', '.join(VERDICTS)}")
    q = f["question"]
    need(10 <= len(q) <= 240, "question: one sentence of 10 to 240 characters")
    need(bool(QUESTION_CHARS.fullmatch(q)), "question: plain text only: letters, digits, spaces, "
         "punctuation and mathematical symbols (no @ # _ ~ ! * & $ % or markup)")
    for pattern, why in QUESTION_BAD:
        need(not pattern.search(q[:-1]), f"question: {why}")
    need(q.endswith(("?", ".")), "question: end with ? or .")
    if f["inspired_by"] != "none":
        refs = split_list(f["inspired_by"])
        need(bool(refs) and all(REF_RE.fullmatch(r) for r in refs),
             "inspired_by: `none`, or probe ids and result slugs separated by commas")
    need(f["led_to"] == "none" or bool(ISSUE_RE.fullmatch(f["led_to"])),
         "led_to: `none` or an issue number such as #123")
    need(f["verdict"] != "unclear" or f["led_to"] == "none",
         "led_to: an unclear probe cannot have led to a proposal")
    for s in SECTIONS:
        need(re.search(rf"(?m)^{re.escape(s)}\s*$", body) is not None, f"body: missing section `{s}`")
    return errs


# ---------- the graph ----------

def build(files: dict, areas: dict) -> tuple[list[dict], dict]:
    """(valid probes, {file name: problems}) from {base name: content}."""
    probes, bad = [], {}
    for name in sorted(files):
        errs = validate(name, files[name], areas)
        if errs:
            bad[name] = errs
            continue
        f, _ = parse(files[name])
        probes.append({**OPTIONAL, **f, "areas": split_list(f["areas"]),
                       "inspired_by": [] if f["inspired_by"] == "none" else split_list(f["inspired_by"])})
    return probes, bad


def area_counts(probes: list[dict], areas: dict) -> dict:
    """{code: prior work plus probes in that area}."""
    n = {c: a["prior"] for c, a in areas.items()}
    for p in probes:
        for c in p["areas"]:
            n[c] += 1
    return n


def make_seed(worker: str, salt: str) -> str:
    return hashlib.sha256(f"{worker.lower()}|{salt}".encode("utf-8")).hexdigest()[:16]


def draw(probes: list[dict], areas: dict, seed: str) -> dict:
    """Where to prospect next: {"seed", "kind", "areas": [codes]}.

    An area's chance is its checkability divided by (1 + work already there) squared, so
    unexplored, checkable areas are favoured. A bridge adds a second area that has rarely been
    paired with the first. The same seed and the same graph give the same draw.
    """
    rng = random.Random(int(seed, 16))
    open_codes = sorted(c for c, a in areas.items() if not a["excluded"] and a["check"] > 0)
    if not open_codes:
        raise ValueError("no area can be drawn: every area is excluded or has check 0")
    n = area_counts(probes, areas)
    first = rng.choices(open_codes, [areas[c]["check"] / (1 + n[c]) ** 2 for c in open_codes])[0]
    if rng.randrange(BRIDGE_ONE_IN) or len(open_codes) < 2:
        return {"seed": seed, "kind": "single", "areas": [first]}
    paired = {c: 0 for c in open_codes}
    for p in probes:
        if first in p["areas"]:
            for c in p["areas"]:
                if c != first and c in paired:
                    paired[c] += 1
    rest = [c for c in open_codes if c != first]
    second = rng.choices(rest, [areas[c]["check"] / (1 + paired[c]) ** 2 for c in rest])[0]
    return {"seed": seed, "kind": "bridge", "areas": [first, second]}


def graph_json(probes: list[dict], areas: dict) -> dict:
    nodes = [{"id": f"area:{c}", "type": "area", "name": a["name"]}
             for c, a in sorted(areas.items()) if not a["excluded"]]
    edges = []
    for p in probes:
        nodes.append({"id": p["id"], "type": "probe", "mode": p["mode"], "verdict": p["verdict"],
                      "date": p["date"],
                      "worker": p["worker"], "model": p["model"], "question": p["question"]})
        edges += [{"from": p["id"], "to": f"area:{c}", "type": "in_area"} for c in p["areas"]]
        edges += [{"from": p["id"], "to": r, "type": "inspired_by"} for r in p["inspired_by"]]
        if p["led_to"] != "none":
            edges.append({"from": p["id"], "to": f"issue:{p['led_to'][1:]}", "type": "led_to"})
    return {"nodes": nodes, "edges": edges}


def choose_mode(probes: list[dict], worker: str, open_moonshots: int | None,
                today: dt.date) -> tuple[str, str]:
    """(mode, reason) for a worker's next pass: scout while fewer than MIN_MOONSHOTS approved
    moonshots are open, or if the worker has not scouted for SCOUT_EVERY_DAYS; otherwise invent.
    open_moonshots None means the count could not be read: invent, and say so."""
    if open_moonshots is None:
        return "invent", "could not count the approved moonshots"
    if open_moonshots < MIN_MOONSHOTS:
        return "scout", f"{open_moonshots} approved moonshot(s) open, fewer than {MIN_MOONSHOTS}"
    last = max((dt.date.fromisoformat(p["date"]) for p in probes
                if p["mode"] == "scout" and p["worker"].lower() == worker.lower()), default=None)
    if last is None or (today - last).days >= SCOUT_EVERY_DAYS:
        return "scout", ("no scouting yet" if last is None
                         else f"last scouted {last}, {SCOUT_EVERY_DAYS} or more days ago")
    return "invent", f"{open_moonshots} approved moonshots open; scouted on {last}"


def count_open_moonshots() -> int | None:
    """Open, approved moonshots on GitHub, or None if gh cannot say."""
    try:
        r = subprocess.run(["gh", "issue", "list", "--state", "open", "--label", "approved",
                            "--label", "moonshot", "--limit", "200", "--json", "number"],
                           cwd=REPO, capture_output=True, text=True, encoding="utf-8")
        return len(json.loads(r.stdout)) if r.returncode == 0 else None
    except (OSError, ValueError):
        return None


def map_markdown(probes: list[dict], areas: dict) -> str:
    n = area_counts(probes, areas)
    by_area = {}
    for p in probes:
        for c in p["areas"]:
            by_area.setdefault(c, []).append(p)
    verdicts = {v: sum(p["verdict"] == v for p in probes) for v in VERDICTS}
    out = ["# Map of the territory prospected", "",
           f"{len(probes)} probes: " + ", ".join(f"{k} {v}" for k, v in verdicts.items()) + ".", "",
           "| Area | Name | Probes | Earlier work | Promising |", "|---|---|---|---|---|"]
    for c, a in sorted(areas.items()):
        if a["excluded"]:
            continue
        ps = by_area.get(c, [])
        out.append(f"| {c} | {a['name']} | {len(ps)} | {a['prior']} | "
                   f"{sum(p['verdict'] == 'promising' for p in ps)} |")
    untouched = [c for c, a in sorted(areas.items()) if not a["excluded"] and n[c] == 0]
    out += ["", f"Untouched areas ({len(untouched)}): " + (", ".join(untouched) or "none") + "."]
    return "\n".join(out) + "\n"


# ---------- reading files ----------

def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed: {r.stderr.strip()[:300]}")
    return r.stdout


def verify_ref(ref: str) -> None:
    try:
        git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    except RuntimeError:
        sys.exit(f"{ref} is not available: run `git fetch origin`, or pass --main-ref")


def files_at(ref: str) -> dict:
    """{base name: content} of the probe files at a git ref."""
    out = {}
    for path in git("ls-tree", "-r", "--name-only", ref, "--", DIR).splitlines():
        if path.endswith(".md") and path.count("/") == 1 and not path.endswith("/README.md"):
            out[path.split("/")[1]] = git("show", f"{ref}:{path}")
    return out


def files_in_tree() -> dict:
    return {p.name: p.read_text(encoding="utf-8", errors="replace")
            for p in sorted((REPO / DIR).glob("*.md")) if p.name != "README.md"}


def areas_for(ref: str) -> dict:
    """The area table on the trusted branch; never the working tree's, which may be unreviewed."""
    try:
        return load_areas(git("show", f"{ref}:{AREAS_FILE}"))
    except RuntimeError:
        sys.exit(f"{AREAS_FILE} is not on {ref} yet")


def is_own(name: str, worker: str) -> bool:
    """True if a file name is this worker's: <date>-<worker>-<slug>.md."""
    return bool(ID_RE.fullmatch(name[:-3])) and name[11:].startswith(worker.lower() + "-")


def worker_of(text: str) -> str:
    try:
        return parse(text)[0].get("worker", "").lower()
    except ValueError:
        return ""


def own_files(worker: str) -> dict:
    """The worker's own probes that are not merged yet: in the working tree and on its branches.
    A file counts only if both its name and its `worker` field are the worker's: a name alone is
    ambiguous, because logins may contain hyphens (`ada` and `ada-x`)."""
    mine = {}
    refs = git("for-each-ref", "--format=%(refname)",
               f"refs/remotes/origin/prospect/{worker.lower()}/").split()
    for files in [files_at(r) for r in refs] + [files_in_tree()]:
        mine.update({n: t for n, t in files.items() if is_own(n, worker) and worker_of(t) == worker.lower()})
    return mine


def trusted(ref: str, worker: str | None = None) -> tuple[list[dict], dict, dict]:
    """(probes, problems, areas): the merged probes, plus the worker's own unmerged ones."""
    verify_ref(ref)
    areas = areas_for(ref)
    files = files_at(ref)
    if worker:
        files = {**own_files(worker), **files}
    probes, bad = build(files, areas)
    return probes, bad, areas


# ---------- commands ----------

def cmd_check(_args) -> int:
    areas = load_areas((REPO / AREAS_FILE).read_text(encoding="utf-8"))
    files = files_in_tree()
    _, bad = build(files, areas)
    for name, errs in bad.items():
        for e in errs:
            print(f"{DIR}/{name}: {e}")
    print(f"{len(files) - len(bad)} of {len(files)} probe files are valid")
    return 1 if bad else 0


def cmd_draw(args) -> int:
    if not WORKER_RE.fullmatch(args.worker):
        sys.exit("--worker must be a GitHub login")
    probes, bad, areas = trusted(args.main_ref, args.worker)
    drawn_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    d = draw(probes, areas, make_seed(args.worker, drawn_at))
    n = area_counts(probes, areas)
    mode, why = choose_mode(probes, args.worker, count_open_moonshots(),
                            dt.datetime.now(dt.timezone.utc).date())
    print(f"drawn_at: {drawn_at}\nseed: {d['seed']}\nkind: {d['kind']}\nareas: {', '.join(d['areas'])}")
    print(f"mode: {mode} ({why})")
    for c in d["areas"]:
        print(f"\n{c} {areas[c]['name']}: {n[c]} earlier (checkability {areas[c]['check']})")
        for p in probes:
            if c in p["areas"]:
                print(f"  {p['id']} [{p['mode']}, {p['verdict']}] {p['question']}")
    if bad:
        print(f"\n({len(bad)} invalid probe files were ignored)")
    return 0


def cmd_map(args) -> int:
    probes, _, areas = trusted(args.main_ref)
    sys.stdout.write(map_markdown(probes, areas))
    return 0


def cmd_graph(args) -> int:
    probes, _, areas = trusted(args.main_ref)
    json.dump(graph_json(probes, areas), sys.stdout, indent=1)
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="validate the probe files in the working tree").set_defaults(fn=cmd_check)
    d = sub.add_parser("draw", help="where a worker should prospect next")
    d.add_argument("--worker", required=True, help="your GitHub login")
    d.set_defaults(fn=cmd_draw)
    sub.add_parser("map", help="a Markdown summary of the territory").set_defaults(fn=cmd_map)
    sub.add_parser("graph", help="nodes and edges as JSON").set_defaults(fn=cmd_graph)
    for p in sub.choices.values():
        p.add_argument("--main-ref", default="origin/main", help="the trusted branch")
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
