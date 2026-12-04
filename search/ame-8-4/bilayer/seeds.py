"""Bilayer seeds: graph-state(8q, 3-uniform) x permuted second layer -> 8 ququarts; scored by defect; then polar iteration.
Usage: python seeds.py nperm workers iters"""
import os, sys, itertools, time
for v in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ.setdefault(v,"1")
import numpy as np
from polar import P, run
def three_uniform(A):
    n=len(A)
    for k in (1,2,3):
        for S in itertools.combinations(range(n),k):
            R=[j for j in range(n) if j not in S]; M=A[np.ix_(S,R)]%2
            M=M.copy(); r=0
            for c in range(M.shape[1]):
                pv=[i for i in range(r,k) if M[i,c]]
                if not pv: continue
                M[[r,pv[0]]]=M[[pv[0],r]]
                for i in range(k):
                    if i!=r and M[i,c]: M[i]^=M[r]
                r+=1
            if r<k: return False
    return True
def graphs(m,seed=1):
    rng=np.random.default_rng(seed); out=[]; tries=0
    while len(out)<m and tries<200000:
        tries+=1; U=np.triu(rng.integers(0,2,(8,8)),1); A=U+U.T
        if three_uniform(A): out.append(A)
    return out
def graph_state(A):
    n=8; psi=np.ones(2**n,complex)
    idx=np.arange(2**n); bits=[(idx>>(n-1-i))&1 for i in range(n)]
    ph=np.zeros(2**n,int)
    for i in range(n):
        for j in range(i+1,n):
            if A[i,j]: ph+=bits[i]*bits[j]
    return ((-1.0)**ph/np.sqrt(2**n)).reshape([2]*n)
def combine(l1,l2,sig):
    t=np.einsum('abcdefgh,ABCDEFGH->abcdefghABCDEFGH',l1,l2)
    order=[]
    for j in range(8): order+= [j,8+sig[j]]
    return np.transpose(t,order).reshape([4]*8)
def work(a):
    seed,nperm,graphs_,=a; rng=np.random.default_rng(seed); p=P(8,4); best=[]
    for _ in range(nperm):
        i1,i2=rng.integers(len(graphs_),size=2); sig=rng.permutation(8)
        psi=combine(graph_state(graphs_[i1]),graph_state(graphs_[i2]),sig)
        best.append((p.defect(psi),i1,i2,tuple(sig)))
    best.sort(key=lambda x:x[0]); return best[:5]
if __name__=="__main__":
    nperm,w=int(sys.argv[1]),int(sys.argv[2]); G=graphs(12)
    print("3-uniform graphs found",len(G),flush=True)
    from multiprocessing import Pool
    t=time.time()
    with Pool(w) as pool: R=pool.map(work,[(s,nperm//w,G) for s in range(w)])
    allb=sorted([x for r in R for x in r],key=lambda x:x[0]); print("scored in",time.time()-t)
    print("top seed defects",[round(x[0],4) for x in allb[:10]], "max-AME-defect-ref random ~", 35*(1-1/256)/1)
    import pickle; pickle.dump((G,allb),open("../bulk/seeds_top.pkl","wb"))
