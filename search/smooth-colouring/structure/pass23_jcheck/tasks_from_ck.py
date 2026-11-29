#!/usr/bin/env python3
"""tasks_from_ck.py CKFILE OUT [--select all|unsat|sat|timeout] [--sample K --seed S] [--hard H]
Read a jdfs ck.txt (read-only) and write a task list "<id> <psi2> <psi3> <jdfs verdict> <nodes>".
A task counts as done if some line says "done"; TIMEOUT = only notdone lines.
--sample K: K uniformly random tasks of the selection; --hard H: additionally the H tasks with
the largest jdfs node counts."""
import sys, random

def load(fn):
    st = {}
    for line in open(fn):
        w = line.split()
        if len(w) < 6 or w[0] != "task":
            continue
        tid = int(w[1]); g2, g3 = w[2], w[3]
        nodes = int(w[w.index("nodes") + 1]) if "nodes" in w else -1
        if w[4] == "done":
            st[tid] = (g2, g3, w[5], nodes)
        elif tid not in st or st[tid][2] == "TIMEOUT":
            st[tid] = (g2, g3, "TIMEOUT", nodes)
    return st

def main():
    a = sys.argv[1:]
    ck, out = a[0], a[1]
    opt = {a[i][2:]: a[i + 1] for i in range(2, len(a), 2)}
    st = load(ck)
    sel = opt.get("select", "all").upper()
    ids = sorted(t for t in st if sel == "ALL" or st[t][2] == sel)
    pick = list(ids)
    if "sample" in opt:
        rnd = random.Random(int(opt.get("seed", 1)))
        pick = sorted(rnd.sample(ids, min(int(opt["sample"]), len(ids))))
    if "hard" in opt:
        hard = sorted(ids, key=lambda t: -st[t][3])[:int(opt["hard"])]
        pick = sorted(set(pick) | set(hard))
    with open(out, "w") as f:
        for t in pick:
            g2, g3, v, nd = st[t]
            f.write("%d %s %s %s %d\n" % (t, g2, g3, v, nd))
    print("%s: %d tasks in ck, %d selected (%s) -> %s" % (ck, len(st), len(pick), sel, out))

main()
