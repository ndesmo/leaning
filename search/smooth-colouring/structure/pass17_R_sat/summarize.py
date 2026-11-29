#!/usr/bin/env python3
"""summarize.py OUTDIR N P Q R -- progress of a split-2 run: done/total, SAT/UNSAT, and which
psi(2)-orbit groups are complete.  Task ids index the deterministic list make_tasks(M, 2)."""
import sys, os, json, collections
sys.argv, args = sys.argv[:1], sys.argv[1:]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rsat.py")).read()
exec(src.split("# ---- worker")[0])
d, n, p, q, r = args[0], *map(int, args[1:5])
tasks = make_tasks([p * p, q * q, r], 2)
res = {}
for f in os.listdir(d):
    if f.startswith("task_"):
        o = json.loads(open(os.path.join(d, f)).read())
        res[o["id"]] = o
        assert [tuple(v) for v in o["vals"]] == list(tasks[o["id"]][0]), "task list mismatch"
cnt = collections.Counter(o["result"] for o in res.values())
print("tasks done %d / %d ; results %s" % (len(res), len(tasks), dict(cnt)))
grp = collections.defaultdict(lambda: [0, 0])
for i, (vals, w) in enumerate(tasks):
    grp[vals[0]][1] += 1
    if i in res: grp[vals[0]][0] += 1
for g2, (a, b) in sorted(grp.items()):
    print("psi(2) rep %s : %d / %d done%s" % (g2, a, b, "  COMPLETE" if a == b else ""))
print("max task time %.1fs, total task time %.0fs" % (
    max(o["time"] for o in res.values()), sum(o["time"] for o in res.values())))
for o in res.values():
    if o["result"] == "SAT": print("SAT task", o["id"], o.get("wit"))
