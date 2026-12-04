"""Exhaustive search for F2-linear codes D (dim r, length n over the alphabet F2^2) with pair-min-distance
>= n - t, in geometric form: n subspaces U_1..U_n (dim <= 2) of F2^r such that every hyperplane contains
at most t of them.  C = D^perp (dim 2n - r) is then exactly a support code with every pi_A surjective for
|A| = n - t - 1 ... (see README).  Normalisation used for (r,n,t) = (7,8,3): U1,U2,U3 = <e1,e2>,<e3,e4>,<e5,e6>
(some triple spans 6 by the MacWilliams count), U4 = <e7, b>, b in {(1,0,0),(1,1,0),(1,1,1)} pattern,
U5<U6<U7<U8 free.  Generic mode ('free'): U1 fixed = <e1,e2> (or point), rest increasing; only for tiny r.
Usage: python configs.py 7 8 3     -> writes bulk/configs_r7_n8_t3.txt (one config per line)"""
import sys, itertools
r,n,t=map(int,sys.argv[1:4])
N=1<<r
def span(gens):
    s={0}
    for g in gens: s|={x^g for x in s}
    return frozenset(s)
subs=set()
for a in range(1,N):
    subs.add(span([a]))
    for b in range(a+1,N): subs.add(span([a,b]))
subs=sorted(subs,key=lambda S:(len(S),sorted(S)))
idx={S:i for i,S in enumerate(subs)}
def par(x): return bin(x).count('1')&1
inc=[sum(1<<(h-1) for h in range(1,N) if all(par(h&x)==0 for x in S)) for S in subs]
allow_points = '--points' in sys.argv
import os; CAP=int(os.environ.get("CAP","0"))
sols=[]
def search(chosen,cnt,start,need):
    if CAP and len(sols)>=CAP: return
    if need==0: sols.append(tuple(chosen)); return
    sat=0
    for h in range(N-1):
        if cnt[h]>=t: sat|=1<<h
    for i in range(start,len(subs)):
        if inc[i]&sat: continue
        if len(subs[i])==2 and not allow_points: continue
        c2=cnt[:]; m=inc[i]; h=0
        while m:
            if m&1: c2[h]+=1
            m>>=1; h+=1
        search(chosen+[i],c2,i+1,need-1)
def run(fixed):
    cnt=[0]*(N-1)
    for i in fixed:
        m=inc[i];h=0
        while m:
            if m&1: cnt[h]+=1
            m>>=1;h+=1
    if max(cnt)>t: return
    search(list(fixed),cnt,0,n-len(fixed))
if (r,n,t)==(7,8,3):
    U=[idx[span([1,2])],idx[span([4,8])],idx[span([16,32])]]
    if '--weak' in sys.argv:
        run(U); print('weak (only U1..U3 fixed):',len(sols))
    else:
      for b in [1,1|4,1|4|16]:
        before=len(sols); run(U+[idx[span([64,b])]]); print('b=%d: %d'%(b,len(sols)-before),flush=True)
elif '--frame' in sys.argv:
    run([idx[span([1,2])],idx[span([4,8])],idx[span([16,32])]]); print('frame-normalised (U1..U3 span F2^6):',len(sols))
else:
    for first in (subs if allow_points else [s for s in subs if len(s)==4])[:1]:
        run([idx[first]])
out='bulk/configs_r%d_n%d_t%d%s.txt'%(r,n,t,'_pts' if allow_points else '')
with open(out,'w') as f:
    for s in sols: f.write(' '.join(','.join(map(str,sorted(subs[i]))) for i in s)+'\n')
print(len(sols),'configs ->',out)
