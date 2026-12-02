"""Which shapes attain the maximum of E|M_T|^6, and is the value a function of simple
statistics?  Usage: python ties.py N"""
import sys, re, collections
sys.argv = [sys.argv[0], sys.argv[1]]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import trees
for n in range(4, int(sys.argv[1]) + 1):
    d = trees.shapes[n]; top = d[trees.cat(n)][0]
    mx = {s for s, v in d.items() if v[0] == top}
    av = {s for s in d if "((xx)(xx))" not in s}
    # statistic: number of cherries (xx)
    by = collections.defaultdict(set)
    for s, v in d.items(): by[s.count("(xx)")].add(v[0])
    print(n, "maximisers", len(mx), "| shapes avoiding ((xx)(xx))", len(av), "| equal sets:", mx == av,
          "| above cat:", sum(v[0] > top for v in d.values()),
          "| distinct values by #cherries:", {k: len(v) for k, v in sorted(by.items())})
