# direct test of E(N_l - c)_+ <= E(D - c)_+ at the last stage, hill-climbing the classes to maximize the gap
import sys,random
from brk import *
L=int(sys.argv[1]); seed=int(sys.argv[2]); R=int(sys.argv[3]); S=int(sys.argv[4])
rng=random.Random(seed); fs=factor(L); ds=divisors(fs); k=len(fs)
def Ddist(schs):
    dist={1:F(1)}
    for (p,e),sch in zip(fs[:-1],schs[:-1]):
        M=Mbounds(p,e,sch); nd={}
        for d,pr in dist.items():
            for t in range(e+1):
                pt=M[t]-(M[t+1] if t<e else 0)
                if pt: nd[d*(1+t)]=nd.get(d*(1+t),0)+pr*pt
        dist=nd
    return dist
def score(cls,schs,pol):
    fs1=fs[:-1]; sub={ex[:-1]:a[:-1] for ex,a in cls.items() if ex[-1]==0}
    st,_=measure(fs1,schs[:-1],sub,rng,pol)
    p,e=fs[-1]; D=Ddist(schs); worst=-1
    for l in range(1,e+1):
        Nd={}
        for x,pr in st:
            n=sum(1 for ex,a in cls.items() if ex[-1]==l and all(x[j]%(fs[j][0]**ex[j])==a[j] for j in range(k-1)))
            Nd[n]=Nd.get(n,0)+pr
        for c in range(0,max(Nd)+2):
            lhs=sum(pr*(n-c) for n,pr in Nd.items() if n>c); rhs=sum(pr*(d-c) for d,pr in D.items() if d>c)
            if rhs>0: worst=max(worst,lhs/rhs)
            elif lhs>0: worst=99
    return worst
viol=0;best=0
for r in range(R):
    schs=randsch(fs,rng); pol=rng.choice(["few","rand"]); cls=randcls(fs,ds,rng); s=score(cls,schs,pol)
    for h in range(S):
        ex=rng.choice(ds); old=cls[ex]
        cls[ex]=tuple(rng.randrange(p**ex[j]) if ex[j] else 0 for j,(p,_) in enumerate(fs))
        s2=score(cls,schs,pol)
        if s2>=s: s=s2
        else: cls[ex]=old
    if s>1: viol+=1; print("VIOL",schs,float(s))
    best=max(best,s)
print("L",L,"viol",viol,"max ratio",float(best))
