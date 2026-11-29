#!/usr/bin/env python3
"""compare.py TASKFILE RESULTFILE -- compare jcnf verdicts (RESULTFILE) with the jdfs verdicts
recorded in TASKFILE (4th column).  Prints agreements, disagreements (critical) and undecided."""
import sys
exp = {}
for line in open(sys.argv[1]):
    w = line.split()
    if w:
        exp[int(w[0])] = (w[1], w[2], w[3])
got = {}
for line in open(sys.argv[2]):
    w = line.split()
    if len(w) > 4 and w[0] == "task":
        tid = int(w[1])
        if w[4] in ("SAT", "UNSAT") or tid not in got:
            got[tid] = (w[2], w[3], w[4])
agree = dis = und = miss = 0; bad = []
for t, (g2, g3, v) in sorted(exp.items()):
    if t not in got:
        miss += 1; continue
    h2, h3, u = got[t]
    assert (g2, g3) == (h2, h3), ("task values differ", t)
    if u == "UNKNOWN":
        und += 1
    elif v == "TIMEOUT":
        pass  # no jdfs verdict to compare; reported in 'newly' below
    elif u == v:
        agree += 1
    else:
        dis += 1; bad.append((t, v, u))
newly = [(t, got[t][2]) for t in exp if exp[t][2] == "TIMEOUT" and t in got and got[t][2] != "UNKNOWN"]
print("%s: %d tasks; compared %d: agree %d, DISAGREE %d, jcnf-undecided %d, not run %d; "
      "jdfs-TIMEOUT decided by jcnf: %s" % (sys.argv[2], len(exp), len(exp) - miss, agree, dis, und, miss,
                                            newly if newly else "none"))
for b in bad:
    print("  DISAGREEMENT task %d: jdfs %s, jcnf %s" % b)
