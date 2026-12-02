import random, time
from blocklib import *
rng=random.Random(5)
def ev(fac,th):
    MZ=[];i=0
    for q,e in fac: MZ.append(theta_lists(q,e,th[i:i+e])); i+=e
    return nu_general(MZ,True)
for L in [34459425,38513475,80405325,89864775]:
    fac=factor(L); n=sum(e for _,e in fac); t=time.time()
    # start from best integer k, then coordinate/random search; objective nu (and, if 0, Lemma-A style value)
    best=(-1,None)
    for ks in kvecs(fac):
        th=[0.0 if j<k else 1.0 for (q,e),k in zip(fac,ks) for j in range(e)]
        v=ev(fac,th)
        if v>best[0]: best=(v,th)
    v,th=best
    for it in range(4000):
        th2=[min(1,max(0,x+rng.gauss(0,0.15))) if rng.random()<0.3 else x for x in th]
        v2=ev(fac,th2)
        if v2>=v: v,th=v2,th2
    print(L,fac,"nu %.5f"%v,[round(x,3) for x in th],"%.0fs"%(time.time()-t),flush=True)
