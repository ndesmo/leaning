import sys,random,itertools
from brk import *
L=int(sys.argv[1]); seed=int(sys.argv[2]); restarts=int(sys.argv[3]); steps=int(sys.argv[4])
rng=random.Random(seed); fs=factor(L); ds=divisors(fs)
# enumerate schemes (small) to get several with V<1 and moderately large V
opts=[]
for i,(p,e) in enumerate(fs):
    o=[list(c) for c in itertools.product(range(p),repeat=e)]
    if i==0: o.append("cond")
    opts.append(o)
allsch=list(itertools.product(*opts))
if len(allsch)>4000: allsch=rng.sample(allsch,4000)
vals=sorted(((Vbound(fs,list(s))[0],s) for s in allsch),key=lambda t:t[0])
print("min V",float(vals[0][0]),vals[0][1])
picks=[vals[0]]+[v for v in vals if 0<v[0]<1][-3:]+[v for v in vals if 0<v[0]][:2]
best=0; viol=0
for V,s in picks:
    s=list(s)
    for r in range(restarts):
        cls=randcls(fs,ds,rng); pol=rng.choice(["few","rand"])
        st,_=measure(fs,s,cls,rng,pol); cov=covered(fs,cls,st)
        for h in range(steps):
            ex=rng.choice(ds); old=cls[ex]
            cls[ex]=tuple(rng.randrange(p**ex[j]) if ex[j] else 0 for j,(p,_) in enumerate(fs))
            st,_=measure(fs,s,cls,rng,pol); c2=covered(fs,cls,st)
            if c2>=cov: cov=c2
            else: cls[ex]=old
        if cov>V: viol+=1; print("VIOL",s,cov,V)
        best=max(best,cov/V if V else (1 if cov else 0))
    print("V=%.4f sch=%s best cov/V so far %.4f"%(V,s,best),flush=True)
print("L",L,"viol",viol)
