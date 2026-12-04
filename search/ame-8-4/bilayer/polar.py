"""Alternating polar projection search for AME(n,d). Usage: python polar.py n d nstarts mode iters workers [alpha] [seed0]
mode: avg (average of all cut projections, damped) | seq (sequential per-cut damped projections)"""
import os, sys, itertools, time
for v in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ.setdefault(v,"1")
import numpy as np

class P:
    def __init__(s,n,d):
        s.n,s.d,s.k=n,d,n//2; s.DA=d**s.k
        s.cuts=[A for A in itertools.combinations(range(n),s.k) if not(n%2==0 and 0 not in A)]
        s.perm=[list(A)+[i for i in range(n) if i not in A] for A in s.cuts]
        s.inv=[list(np.argsort(p)) for p in s.perm]
    def mat(s,psi,i): return np.transpose(psi,s.perm[i]).reshape(s.DA,-1)
    def unmat(s,M,i): return np.transpose(M.reshape([s.d]*s.n),s.inv[i])
    def proj(s,psi,i):
        M=s.mat(psi,i); U,_,Vh=np.linalg.svd(M,full_matrices=False)
        return s.unmat(U@Vh/np.sqrt(s.DA),i)   # rows orthonormal * 1/sqrt(DA)
    def defect(s,psi):
        f=0.
        for i in range(len(s.cuts)):
            M=s.mat(psi,i); G=M@M.conj().T; G-=np.eye(s.DA)/s.DA; f+=np.vdot(G,G).real
        return f
def rnd(p,rng):
    x=rng.normal(size=[p.d]*p.n)+1j*rng.normal(size=[p.d]*p.n); return x/np.linalg.norm(x)
def run(p,psi,mode,iters,alpha,tol=1e-12,rng=None):
    psi=psi/np.linalg.norm(psi); hist=[]
    for it in range(iters):
        if mode=="avg":
            t=sum(p.proj(psi,i) for i in range(len(p.cuts)))
            t/=np.linalg.norm(t); psi=(1-alpha)*psi+alpha*t
        else:
            for i in (rng.permutation(len(p.cuts)) if rng is not None else range(len(p.cuts))):
                t=p.proj(psi,i); t/=np.linalg.norm(t); psi=(1-alpha)*psi+alpha*t; psi/=np.linalg.norm(psi)
        psi/=np.linalg.norm(psi)
        if it%10==0 or it==iters-1:
            f=p.defect(psi); hist.append(f)
            if f<tol: break
    return psi,p.defect(psi),it
def work(a):
    n,d,mode,iters,alpha,seed=a; p=P(n,d); rng=np.random.default_rng(seed)
    psi,f,it=run(p,rnd(p,rng),mode,iters,alpha,rng=rng); return seed,f,it
if __name__=="__main__":
    n,d,ns,mode,iters,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
    alpha=float(sys.argv[7]) if len(sys.argv)>7 else 1.0; s0=int(sys.argv[8]) if len(sys.argv)>8 else 0
    from multiprocessing import Pool
    t=time.time()
    with Pool(w) as pool: R=pool.map(work,[(n,d,mode,iters,alpha,s0+i) for i in range(ns)])
    fs=np.array([r[1] for r in R]); 
    print(f"n={n} d={d} mode={mode} alpha={alpha} iters={iters}: success(<1e-10) {np.sum(fs<1e-10)}/{ns}; defects sorted:",np.sort(fs)[:8].round(8),f"median {np.median(fs):.3g} t={time.time()-t:.0f}s")
