#!/usr/bin/env python3
"""cmp_jsat.py CKPT JSATDIR -- compare jdfs per-task results (checkpoint file) with jsat.py
task_<id>.txt files in JSATDIR (same task ids, same task values). Prints agreement counts."""
import sys, os, json, glob
jd = {}
for line in open(sys.argv[1]):
    t = line.split()
    if len(t) > 2 and t[0] == "task" and " done " in line:
        res = "SAT" if " SAT " in line else ("UNSAT" if " UNSAT " in line else None)
        jd[int(t[1])] = (res, t[2:4])
agree = dis = miss = 0
for f in glob.glob(os.path.join(sys.argv[2], "task_*.txt")):
    o = json.loads(open(f).read())
    if o["result"] not in ("SAT", "UNSAT"): continue
    i = o["id"]
    if i not in jd: miss += 1; continue
    vals = [",".join(map(str, v)) for v in o["vals"]]
    if vals != jd[i][1][:len(vals)]: print("VALUE MISMATCH task", i, vals, jd[i][1]); dis += 1; continue
    if jd[i][0] == o["result"]: agree += 1
    else: dis += 1; print("RESULT MISMATCH task", i, o["result"], jd[i][0])
print("%s vs %s: jsat tasks compared %d, agree %d, disagree %d, missing in jdfs %d, jdfs SAT total %d / %d"
      % (sys.argv[1], sys.argv[2], agree + dis, agree, dis, miss, sum(1 for v in jd.values() if v[0] == "SAT"), len(jd)))
