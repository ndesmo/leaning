"""LNS: start from SA best at K=72 words, keep ~keep codewords, CP-SAT re-optimise the rest (exactly 72 words) minimising holes.
usage: python lns.py infile rounds keep seed"""
import sys, random
from ortools.sat.python import cp_model
sys.path.insert(0,'..')
from common import ball
N=6; W=729; K=72
B=[ball(w,N) for w in range(W)]
code=[sum(int(c)*3**i for i,c in enumerate(l.strip())) for l in open(sys.argv[1]) if l.strip()]
rounds,keep,seed=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rng=random.Random(seed)
def holes(c):
    cov=set(b for w in c for b in B[w]); return W-len(cov)
cur=list(code); print('start',len(cur),holes(cur),flush=True)
for r in range(rounds):
    fixed=rng.sample(cur,keep); fs=set(fixed)
    cov=set(b for w in fixed for b in B[w]); unc=[w for w in range(W) if w not in cov]
    cand=sorted(set(b for w in unc for b in B[w])-fs)
    m=cp_model.CpModel(); x={c:m.NewBoolVar('') for c in cand}; h={w:m.NewBoolVar('') for w in unc}
    for w in unc: m.AddBoolOr([x[b] for b in B[w] if b in x]+[h[w]])
    m.Add(sum(x.values())<=K-keep)
    m.Minimize(sum(h.values()))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=20; s.parameters.num_workers=4; s.parameters.random_seed=rng.randrange(10**6)
    st=s.Solve(m)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        new=fixed+[c for c in cand if s.Value(x[c])]
        while len(new)<K: 
            w=rng.randrange(W)
            if w not in new: new.append(w)
        hn=holes(new)
        if hn<=holes(cur): cur=new
    print(r,holes(cur),flush=True)
    if holes(cur)==0: break
open(f'bulk/lns_s{seed}.txt','w').write('\n'.join(''.join(str((w//3**i)%3) for i in range(N)) for w in sorted(cur))+'\n')
print('final',holes(cur))
