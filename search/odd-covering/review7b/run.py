import sys,random
from brk import *
L=int(sys.argv[1]); seed=int(sys.argv[2]); iters=int(sys.argv[3]); hc=int(sys.argv[4]) if len(sys.argv)>4 else 0
rng=random.Random(seed); fs=factor(L); ds=divisors(fs)
worst=-9; viol=0
def evalc(cls,sch,pol):
    V,per=Vbound(fs,sch)
    st,sc=measure(fs,sch,cls,rng,pol)
    cov=covered(fs,cls,st)
    bad=[]
    if cov>V: bad.append(("total",cov,V))
    for i in range(len(fs)):
        for l in range(len(sc[i])):
            if sch[i]!="cond" and sc[i][l]>per[i][l]: bad.append(("stage",i,l,sc[i][l],per[i][l]))
            if sch[i]=="cond" and sc[i][l]>0: bad.append(("condstage",i,l))
    return cov,V,bad
for it in range(iters):
    cls=randcls(fs,ds,rng); sch=randsch(fs,rng); pol=rng.choice(["few","many","rand"])
    cov,V,bad=evalc(cls,sch,pol)
    for h in range(hc):  # hill climb on covered - V (V fixed for fixed sch) -> maximize cov
        ex=rng.choice(ds); old=cls[ex]
        cls[ex]=tuple(rng.randrange(p**ex[j]) if ex[j] else 0 for j,(p,_) in enumerate(fs))
        c2,V2,b2=evalc(cls,sch,pol)
        if c2>=cov: cov,bad=c2,b2
        else: cls[ex]=old
        if b2: bad=b2
    if bad: viol+=1; print("VIOL",sch,pol,bad[:2])
    worst=max(worst,float(cov/V) if V else 0)
print("L",L,"iters",iters,"viol",viol,"max cov/V",worst)
