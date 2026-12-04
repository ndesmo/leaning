"""Random sampling of (8,2^6,>=5) additive codes = 8 subspaces (dim 1 or 2) of F2^6, every hyperplane containing
<= 3 of them, by randomised DFS (U1..U3 = standard frame, rest random order).  Records the weight distribution
of C = D^perp and number of points (dim-1 subspaces).  Usage: python sample_k10.py nsamples seed > bulk/k10_samples.txt"""
import sys, random, itertools
r,n,t=6,8,3; Nn=1<<r
def span(g):
    s={0}
    for x in g: s|={y^x for y in s}
    return frozenset(s)
subs=sorted({span([a]) for a in range(1,Nn)}|{span([a,b]) for a in range(1,Nn) for b in range(a+1,Nn)},key=lambda S:(len(S),sorted(S)))
idx={S:i for i,S in enumerate(subs)}
par=lambda x: bin(x).count('1')&1
inc=[[h for h in range(1,Nn) if all(par(h&x)==0 for x in S)] for S in subs]
def dfs(ch,cnt,rng):
    if len(ch)==n: return ch
    order=list(range(len(subs))); rng.shuffle(order)
    for i in order[:400]:
        if i in ch or any(cnt[h]>=t for h in inc[i]): continue
        for h in inc[i]: cnt[h]+=1
        res=dfs(ch+[i],cnt,rng)
        if res: return res
        for h in inc[i]: cnt[h]-=1
    return None
ns,seed=int(sys.argv[1]),int(sys.argv[2])
for s in range(ns):
    rng=random.Random(seed*100000+s)
    fr=[idx[span([1,2])],idx[span([4,8])],idx[span([16,32])]]
    cnt={h:0 for h in range(1,Nn)}
    for i in fr:
        for h in inc[i]: cnt[h]+=1
    res=dfs(fr,cnt,rng)
    if res: print(' '.join(','.join(map(str,sorted(subs[i]))) for i in res),flush=True)
