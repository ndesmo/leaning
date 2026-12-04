import random, sys, itertools
from fractions import Fraction as F
def fac(L):
    f=[];p=3
    while L>1:
        if L%p==0:
            e=0
            while L%p==0: L//=p;e+=1
            f.append((p,e))
        p+=2
    return f
def divs(L): return [d for d in range(2,L+1) if L%d==0]
def Mb(p,e,s):
    if s=='cond':
        w=sum(F(1,p**l) for l in range(1,e+1)); return [F(1)]+[min(F(1),F(1,p**l)/(1-w)) for l in range(1,e+1)]
    M=[F(1)]
    for c in s: M.append(M[-1]/(p-c))
    return M
def Vf(fa,sch):
    law={1:F(1)};tot=F(0)
    for (p,e),s in zip(fa,sch):
        M=Mb(p,e,s)
        if s!='cond':
            for l in range(1,e+1):
                c=s[l-1]; tot+=M[l]*sum(pv*(v-c) for v,pv in law.items() if v>c)
        nl={}
        for v,pv in law.items():
            for t in range(e+1):
                pt=M[t]-(M[t+1] if t<e else 0)
                if pt: nl[v*(t+1)]=nl.get(v*(t+1),0)+pv*pt
        law=nl
    return tot
def measure(fa,sch,cls,rng):
    # returns dict x mod L -> mass; cls: d->a
    dist={ (0,1):F(1) }  # (residue, modulus) prefix
    for (p,e),s in zip(fa,sch):
        pe=p**e; nd={}
        for (y,m0),my in dist.items():
            if s=='cond':
                pure=set()
                for l in range(1,e+1):
                    d=p**l
                    if d in cls:
                        for x in range(pe):
                            if x%d==cls[d]%d: pure.add(x)
                ok=[x for x in range(pe) if x not in pure]
                px={x:F(1,len(ok)) for x in ok}
            else:
                px={0:F(1)}  # residue mod p^(l-1)
                for l in range(1,e+1):
                    c=s[l-1]; npx={}
                    act=set()
                    for d,a in cls.items():
                        pl=1;dd=d
                        while dd%p==0: dd//=p; pl*=p
                        if pl==p**l and m0%dd==0 and all(dd%q for q in range(p+1,p**e+2) if q%2 and all(q%r for r in range(3,int(q**.5)+1,2))) :
                            pass
                        # largest prime of d must be p: dd | m0 (prefix modulus contains only smaller primes)
                        if pl==p**l and m0%dd==0 and y%dd==a%dd:
                            act.add(a%(p**l))
                    for u,mu in px.items():
                        ch=[u+k*p**(l-1) for k in range(p)]
                        a_=[x for x in ch if x in act]; rng.shuffle(a_)
                        ina=[x for x in ch if x not in act]; rng.shuffle(ina)
                        kill=set((a_+ina)[:c])
                        for x in ch:
                            if x not in kill: npx[x]=mu/(p-c)
                    px=npx
            for x,mx in px.items():
                # CRT combine
                M=m0*pe
                for z in range(y,M,m0):
                    if z%pe==x: break
                nd[(z,M)]=nd.get((z,M),0)+my*mx
        dist=nd
    return {z:m for (z,M),m in dist.items()}
def covered(mass,cls):
    return sum(m for x,m in mass.items() if any(x%d==a for d,a in cls.items()))
