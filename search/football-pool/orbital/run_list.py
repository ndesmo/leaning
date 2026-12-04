"""Run the orbit IP for a list of group specs (one per line, '#' comments) and append jsonl."""
import sys, json
from orbital import solve
n = int(sys.argv[1]); fn = sys.argv[2]; tl = float(sys.argv[3]); outfn = sys.argv[4]
workers = int(sys.argv[5]) if len(sys.argv) > 5 else 8
out = open(outfn, "a")
for line in open(fn):
    line = line.split('#')[0].strip()
    if not line: continue
    from orbital import solve as S
    import orbital
    r = orbital.solve(n, line, tl, workers); r.pop('z', None)
    print(json.dumps(r), flush=True); out.write(json.dumps(r) + "\n"); out.flush()
