import sys,random
sys.path.insert(0,'../floor')
import check
from brk import Vbound
rng=random.Random(5)
P=check.primes_upto(400)
bad=0;mism=0
for it in range(3000):
    k=rng.randint(1,5)
    prof=[rng.randint(1,3) for _ in range(k)]
    # real primes: increasing sequence q_i >= p_i
    qs=[];cur=2
    for i in range(k):
        cands=[p for p in P if p>max(cur,1) and p>=P[i]]
        cur=rng.choice(cands[:4]); qs.append(cur)
    schs=[]
    for i in range(k):
        if i==0 and rng.random()<0.4: schs.append("cond")
        else: schs.append([rng.randrange(P[i]) for _ in range(prof[i])])
    vf=check.value(prof,schs,P)
    v2,_=Vbound(list(zip(P,prof)),schs)
    if vf!=v2: mism+=1
    vr,_=Vbound(list(zip(qs,prof)),schs)
    if vr>vf: bad+=1; print("REDUCTION FAIL",prof,qs,schs,vr,vf)
print("mismatch",mism,"reduction fails",bad)
