"""Exhaustive existence of stabilizer AME(n,4) with given leg types (Z = Z4 Weyl, P = two-qubit Pauli).
DFS over isotropic subgroups with all nonzero weights >= n//2+1; memo on visited subgroups.
Canonical augmentation: each generator is the least admissible element of the new group not in the old one (complete)."""
import sys, itertools
from check import ADD, COM, add, com, wt, close
def search(T):
    n=len(T); d=n//2+1; target=4**n; zero=tuple([0]*n)
    cand=[e for e in itertools.product(range(16),repeat=n) if wt(e)>=d]
    seen=set(); cnt=[0]
    def dfs(G,gens,start):
        key=frozenset(G)
        if key in seen: return None
        seen.add(key); cnt[0]+=1
        if len(G)==target: return G
        for idx in range(start,len(cand)):
            g=cand[idx]
            if g in G or any(com(T,g,h) for h in gens): continue
            H=close(T,G,g)
            if any(wt(h)<d for h in H if h!=zero): continue
            if any(cand[k] in H for k in range(0,idx) if cand[k] not in G): continue  # canonical: g is least new element
            r=dfs(H,gens+[g],idx+1)
            if r: return r
        return None
    r=dfs({zero},[],0)
    return (r is not None), cnt[0]
if __name__=='__main__':
    for T in sys.argv[1:]:
        ok,c=search(T); print(T,'AME exists' if ok else 'NO stabilizer AME','(subgroups visited',c,')',flush=True)
