"""Repair ILP on 73-codes: from a 73-code C, choose 72 words with at least 72-r of them from C (= delete one word and
move up to r others anywhere), minimise uncovered words. usage: python repair.py idx r_max seconds  (idx into bulk/analysis.json reps73)"""
import sys, json
from ortools.sat.python import cp_model
import lib
idx,rmax,sec=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
C=json.load(open('bulk/analysis.json'))['reps73'][idx]
for r in range(0,rmax+1):
    m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in range(729)]; h=[m.NewBoolVar('') for _ in range(729)]
    for w in range(729): m.AddBoolOr([x[b] for b in lib.BALL[w]]+[h[w]])
    m.Add(sum(x)==72); m.Add(sum(x[c] for c in C)>=72-r)
    m.Minimize(sum(h))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=sec; s.parameters.num_workers=2
    st=s.Solve(m)
    print(json.dumps(dict(idx=idx,r=r,status=s.StatusName(st),best=s.ObjectiveValue(),bound=s.BestObjectiveBound())),flush=True)
