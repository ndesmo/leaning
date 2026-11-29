"""Task-by-task comparison of a jdfs2 checkpoint (or --listtasks output) with a jdfs ck.txt.

usage: python compare.py MINE JDFS N P A Q B R [--tasks]
  MINE  jdfs2 ck.txt (or, with --tasks, the output of `jdfs2 ... --listtasks`)
  JDFS  pass22_jdfs ck.txt (read-only)
Tasks are matched by the Aut(G)-orbit of the pair (psi2, psi3), computed here from scratch
(Aut(G) = units acting coordinatewise), so the two programs' task ids need not coincide.
Later lines override earlier ones; a task with only TIMEOUT lines is 'undecided'.
Reports: weight agreement per matched task, agree / DISAGREE / undecided counts.
"""
import sys
from math import gcd


def canon(m, a2, a3):
    if m == 1:
        return (0, 0)
    return min(((u * a2) % m, (u * a3) % m) for u in range(1, m) if gcd(u, m) == 1)


def main():
    a = sys.argv[1:]
    tasks_mode = "--tasks" in a
    a = [x for x in a if x != "--tasks"]
    mine, jd = a[0], a[1]
    n, p, ea, q, eb, r = map(int, a[2:8])
    mods = (p ** ea, q ** eb, r)
    cache = {}

    def key(s2, s3):
        v2 = tuple(map(int, s2.split(","))); v3 = tuple(map(int, s3.split(",")))
        k = (v2, v3)
        if k not in cache:
            cache[k] = tuple(canon(mods[i], v2[i] % mods[i], v3[i] % mods[i]) for i in range(3))
        return cache[k]

    def load(fn, listing=False):
        res, wt = {}, {}
        for line in open(fn):
            w = line.split()
            if len(w) < 5 or w[0] != "task":
                continue
            k = key(w[2], w[3])
            wt[k] = int(w[w.index("weight") + 1])
            if listing:
                res[k] = "LISTED"
            elif w[4] == "done":
                res[k] = w[5]
            elif k not in res or res[k] == "TIMEOUT":
                res[k] = "TIMEOUT"
        return res, wt

    m, mw = load(mine, tasks_mode)
    j, jw = load(jd)
    common = set(m) & set(j)
    wbad = [k for k in common if mw[k] != jw[k]]
    print(f"mine: {len(m)} task keys, jdfs: {len(j)} task keys, common: {len(common)}, "
          f"only mine: {len(set(m)-set(j))}, only jdfs: {len(set(j)-set(m))}, weight mismatches: {len(wbad)}")
    if tasks_mode:
        print("weight sum mine", sum(mw.values()), "jdfs", sum(jw.values()))
        return
    agree = dis = und = 0
    dl = []
    for k in common:
        x, y = m[k], j[k]
        if x == "TIMEOUT" or y == "TIMEOUT":
            und += 1
        elif x == y:
            agree += 1
        else:
            dis += 1; dl.append((k, x, y))
    tally = {}
    for k in m:
        tally[m[k]] = tally.get(m[k], 0) + 1
    print(f"mine status: {tally}")
    print(f"agree {agree}  DISAGREE {dis}  undecided {und}")
    for k, x, y in dl[:50]:
        print("DISAGREE", k, "jdfs2:", x, "jdfs:", y)


main()
