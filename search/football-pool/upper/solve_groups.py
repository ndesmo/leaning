"""CP-SAT: min G-invariant covering code for each group in bulk/groups.pkl. usage: python solve_groups.py part nparts tl"""
import pickle, sys, json, numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0,'..')
from common import ball
from groups import orbits, closure, W, N, X, pw
part,nparts,tl=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
G=pickle.load(open('bulk/groups.pkl','rb'))
items=sorted(G.items(),key=lambda kv:(-1*0,str(kv[0])))
items=[(k,v,closure(v,24)) for k,v in items]
items.sort(key=lambda t:-t[2])
items=items[part::nparts]
B=[ball(w,N) for w in range(W)]
out=open(f'bulk/groups_result_{part}.jsonl','a')
for k,gens,order in items:
    lab=orbits(gens); reps=sorted(set(lab.tolist())); idx={r:i for i,r in enumerate(reps)}
    oid=[idx[l] for l in lab.tolist()]; size=np.bincount(oid)
    m=cp_model.CpModel(); x=[m.NewBoolVar(f'x{i}') for i in range(len(reps))]
    cons=set()
    for w in range(W): cons.add(frozenset(oid[b] for b in B[w]))
    for c in cons: m.AddBoolOr([x[i] for i in c])
    m.Minimize(sum(int(size[i])*x[i] for i in range(len(reps))))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=7
    r=s.Solve(m)
    res=dict(key=str(k),order=order,orbits=len(reps),status=s.StatusName(r))
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        res['best']=int(round(s.ObjectiveValue())); res['bound']=s.BestObjectiveBound()
        code=[w for w in range(W) if s.Value(x[oid[w]])]
        if res['best']<=73: open(f'bulk/inv_{part}_{res["best"]}_{len(reps)}.txt','w').write('\n'.join(''.join(str((w//3**i)%3) for i in range(N)) for w in code)+'\n')
    print(json.dumps(res),flush=True); out.write(json.dumps(res)+'\n'); out.flush()
