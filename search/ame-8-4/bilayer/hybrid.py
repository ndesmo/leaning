import sys,os; sys.path.insert(0,"../numerics")
import numpy as np, time
from scipy.optimize import minimize
import ame_opt
from polar import P, run, rnd
def lbfgs(n,d,psi,maxiter=3000):
    pr=ame_opt.Problem(n,d); x0=np.concatenate([psi.reshape(-1).real,psi.reshape(-1).imag])
    r=minimize(pr.fg,x0,jac=True,method="L-BFGS-B",options=dict(maxiter=maxiter,maxfun=maxiter*2,ftol=1e-30,gtol=1e-14))
    N=len(r.x)//2; return (r.x[:N]+1j*r.x[N:]).reshape([d]*n), r.fun
if __name__=="__main__":
    n,d,ns,pit=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    p=P(n,d); ok=0; res=[]
    for s in range(ns):
        rng=np.random.default_rng(s); psi,f,_=run(p,rnd(p,rng),"seq",pit,0.5,rng=rng)
        psi2,f2=lbfgs(n,d,psi); f2=p.defect(psi2/np.linalg.norm(psi2)); res.append((f,f2)); ok+=f2<1e-10
        print(s,"polar %.2e -> lbfgs %.2e"%(f,f2),flush=True)
    print("success",ok,"/",ns)
