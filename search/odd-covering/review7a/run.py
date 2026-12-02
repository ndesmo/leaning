import sys,random
from t import *
seed=int(sys.argv[1]); L=int(sys.argv[2]); iters=int(sys.argv[3])
rng=random.Random(seed); fa=fac(L); D=divs(L)
worst=-9
for it in range(iters):
    sch=[]
    for i,(p,e) in enumerate(fa):
        if i==0 and rng.random()<0.4: sch.append('cond')
        else: sch.append(tuple(rng.randrange(p) for _ in range(e)))
    V=Vf(fa,sch)
    cls={d:rng.randrange(d) for d in D if rng.random()<0.9}
    cov=covered(measure(fa,sch,cls,rng),cls)
    # hill climb
    for _ in range(40):
        d=rng.choice(D); c2=dict(cls)
        if rng.random()<0.2 and d in c2: del c2[d]
        else: c2[d]=rng.randrange(d)
        cv=covered(measure(fa,sch,c2,rng),c2)
        if cv>=cov: cls,cov=c2,cv
    if cov-V>worst: worst=cov-V; print(it,sch,float(cov),float(V),flush=True)
    if cov>V: print("VIOLATION",sch,cls); break
print("max cov-V",float(worst))
