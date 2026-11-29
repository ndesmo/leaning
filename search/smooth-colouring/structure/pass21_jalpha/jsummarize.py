#!/usr/bin/env python3
"""jsummarize.py OUTDIR N P EA Q EB R -- progress of a jsat.py split-2 run: tasks done (UNSAT/SAT
checkpoints), tasks that hit the JSAT_TLIMIT (timeout_<id>.txt without a task_<id>.txt), and
per-psi(2)-group completeness.  Task ids index the deterministic list make_tasks(M, 2)."""
import sys, os, json, collections
args = sys.argv[1:]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jsat.py")).read()
exec(src.split("# ---- worker")[0])
d = args[0]; n, p, ea, q, eb, r = map(int, args[1:7])
tasks = make_tasks([p ** ea, q ** eb, r], 2)
res = {}; tout = set()
for f in os.listdir(d):
    if f.startswith("task_"):
        o = json.loads(open(os.path.join(d, f)).read())
        res[o["id"]] = o
        assert [tuple(v) for v in o["vals"]] == list(tasks[o["id"]][0]), "task list mismatch"
    elif f.startswith("timeout_"):
        tout.add(int(f[8:-4]))
tout -= set(res)
cnt = collections.Counter(o["result"] for o in res.values())
print("tasks done %d / %d ; results %s ; timed out (to retry) %d" % (len(res), len(tasks), dict(cnt), len(tout)))
grp = collections.defaultdict(lambda: [0, 0, 0])
for i, (vals, w) in enumerate(tasks):
    grp[vals[0]][2] += 1
    if i in res: grp[vals[0]][0] += 1
    if i in tout: grp[vals[0]][1] += 1
for g2, (a, t, b) in sorted(grp.items()):
    if a or t:
        print("psi(2) rep %s : %d / %d done, %d timed out%s" % (g2, a, b, t, "  COMPLETE" if a == b else ""))
print("untouched psi(2) groups: %d of %d" % (sum(1 for v in grp.values() if not v[0] and not v[1]), len(grp)))
if res:
    print("max task time %.1fs, total task time %.0fs" % (
        max(o["time"] for o in res.values()), sum(o["time"] for o in res.values())))
for o in res.values():
    if o["result"] == "SAT": print("SAT task", o["id"], o.get("wit"))
