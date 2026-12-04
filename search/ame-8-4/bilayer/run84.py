"""(8,4) runs. Usage: python run84.py kind nruns iters workers alpha pert
kind: bilayer (top seeds from bulk/seeds_top.pkl) | ame44 (product of two AME(4,4) found by polar) | random"""
import os, sys, time, pickle
for v in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ.setdefault(v,"1")
import numpy as np
from polar import P, run, rnd
from seeds import graph_state, combine
def ame44(rng):
    p=P(4,4)
    while True:
        psi,f,_=run(p,rnd(p,rng),"seq",600,1.0,rng=rng)
        if f<1e-12: return psi
def seed_state(kind,idx,rng,G,top):
    if kind=="random": return rnd(P(8,4),rng)
    if kind=="bilayer":
        _,i1,i2,sig=top[idx%len(top)]
        return combine(graph_state(G[i1]),graph_state(G[i2]),sig)
    a,b=ame44(rng),ame44(rng); t=np.einsum('abcd,efgh->abcdefgh',a,b)
    return np.transpose(t,rng.permutation(8))
def work(a):
    kind,idx,iters,alpha,pert=a; rng=np.random.default_rng(1000+idx)
    G,top=pickle.load(open("../bulk/seeds_top.pkl","rb")); top=top[:20]
    psi=seed_state(kind,idx,rng,G,top); p=P(8,4)
    if pert>0:
        x=rnd(p,rng); psi=psi+pert*x
    psi/=np.linalg.norm(psi); f0=p.defect(psi); t=time.time()
    psi,f,it=run(p,psi,"seq",iters,alpha,rng=rng)
    np.save(f"../bulk/final_{kind}_{idx}.npy",psi)
    return kind,idx,f0,f,it,time.time()-t
if __name__=="__main__":
    kind,nr,iters,w,alpha,pert=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
    from multiprocessing import Pool
    with Pool(w) as pool:
        for r in pool.imap_unordered(work,[(kind,i,iters,alpha,pert) for i in range(nr)]):
            print("%s #%d start %.4f final %.3e iters %d (%.0fs)"%r,flush=True)
