"""python greedy.py QTY N start_t timeout_s : raise t until non-SAT; log to logs/"""
import sys, json, os
from runall import run
qty, N, t, to = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
while True:
    r = run(qty, N, t, to)
    print(qty, N, t, r, flush=True)
    if not r.startswith('SAT'): break
    # jump to actual+1
    d = json.load(open(r.split(' ', 1)[1]))
    import check_pop
    c = check_pop.main(r.split(' ', 1)[1])
    t = max(t, c['minNR' if qty=='NR' else qty]) + 1
