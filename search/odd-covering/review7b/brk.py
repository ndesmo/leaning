# Adversarial test of Lemma B' : build the adaptive measure on Z/L from the definition, compare covered mass to V.
import sys, random, itertools, math
from fractions import Fraction as F

def factor(L):
    fs=[];p=3
    while L>1:
        e=0
        while L%p==0: L//=p;e+=1
        if e: fs.append((p,e))
        p+=2
    return fs

def divisors(fs):
    ds=[()]
    out=[]
    for exps in itertools.product(*[range(e+1) for _,e in fs]):
        if any(exps): out.append(exps)
    return out

def Mbounds(p,e,sch):
    if sch=="cond":
        w=sum(F(1,p**l) for l in range(1,e+1))
        return [F(1)]+[min(F(1),F(1,p**l)/(1-w)) for l in range(1,e+1)]
    out=[F(1)]
    for c in sch: out.append(out[-1]/(p-c))
    return out

def Vbound(fs,schs):
    dist={1:F(1)}; tot=F(0); per=[]
    for (p,e),sch in zip(fs,schs):
        M=Mbounds(p,e,sch)
        st=[]
        for l in range(1,e+1):
            if sch=="cond": st.append(F(0)); continue
            c=sch[l-1]
            t=M[l]*sum(pr*(d-c) for d,pr in dist.items() if d>c); st.append(t); tot+=t
        per.append(st)
        nd={}
        for d,pr in dist.items():
            for t in range(e+1):
                pt=M[t]-(M[t+1] if t<e else 0)
                if pt: nd[d*(1+t)]=nd.get(d*(1+t),0)+pr*pt
        dist=nd
    return tot,per

def measure(fs,schs,cls,rng,policy):
    """cls: dict exps-> residue tuple (x_p mod p^{exps_p} for each prime). Returns list of (prob, x tuple) and stage cover probs."""
    k=len(fs)
    states=[((),F(1))]
    stagecov=[[F(0)]*e for _,e in fs]
    for i,(p,e) in enumerate(fs):
        sch=schs[i]
        # classes whose largest prime index is i
        mine=[(ex,cls[ex]) for ex in cls if ex[i]>0 and all(x==0 for x in ex[i+1:])]
        pure=[(ex,a) for ex,a in mine if all(x==0 for x in ex[:i])]
        new=[]
        for pref,pr in states:
            act=[(ex[i],a[i]) for ex,a in mine if all(a[j]%(fs[j][0]**ex[j])==pref[j]%(fs[j][0]**ex[j]) for j in range(i))]
            if sch=="cond":
                assert i==0
                allowed=[r for r in range(p**e) if not any(r%(p**l)==a for l,a in act)]
                dist={r:F(1,len(allowed)) for r in allowed}
            else:
                dist={}
                def rec(node,l,mass):
                    if l==e: dist[node]=mass; return
                    c=sch[l]; mod=p**l
                    ch=[node+j*mod for j in range(p)]
                    lev=[a for (ll,a) in act if ll==l+1]
                    actch=[x for x in ch if any(a==x for a in lev)]
                    if policy=="few": actch.sort(key=lambda x:sum(a==x for a in lev))
                    elif policy=="many": actch.sort(key=lambda x:-sum(a==x for a in lev))
                    else: rng.shuffle(actch)
                    inact=[x for x in ch if x not in actch]; rng.shuffle(inact)
                    kill=set((actch+inact)[:c])
                    for x in ch:
                        if x not in kill: rec(x,l+1,mass/(p-c))
                rec(0,0,F(1))
            for r,q in dist.items():
                if q==0: continue
                np_=pref+(r,)
                for l,a in act:
                    pass
                for l in range(1,e+1):
                    if any(ll==l and r%(p**l)==a for ll,a in act): stagecov[i][l-1]+=pr*q
                new.append((np_,pr*q))
        states=new
    return states,stagecov

def covered(fs,cls,states):
    tot=F(0)
    for x,pr in states:
        for ex,a in cls.items():
            if all(x[j]%(fs[j][0]**ex[j])==a[j] for j in range(len(fs))):
                tot+=pr;break
    return tot

def randcls(fs,ds,rng):
    return {ex:tuple(rng.randrange(p**ex[j]) if ex[j] else 0 for j,(p,_) in enumerate(fs)) for ex in ds}

def randsch(fs,rng,allowcond=True):
    s=[]
    for i,(p,e) in enumerate(fs):
        if i==0 and allowcond and rng.random()<0.4: s.append("cond")
        else: s.append([rng.randrange(p) for _ in range(e)])
    return s
