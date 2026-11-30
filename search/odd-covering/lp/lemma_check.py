"""Brute-force sanity check of the Lemma on small L (independent of generator code).
For random (and adversarial chain) choices of classes a_{q^j}, j<=k_q, builds the splitting-rule measure mu on Z/L
explicitly as exact integer weights, then checks by brute force over ALL divisors d>1 not among the fixed prime powers
and ALL classes a mod d that  sum_d max_a mu(a mod d) <= bound(k) < W (=total weight), and mu vanishes on fixed classes."""
import sys, random, numpy as np
from fractions import Fraction
def factor(n):
    f=[];p=3
    while n>1:
        e=0
        while n%p==0: n//=p;e+=1
        if e: f.append((p,e))
        p+=2
    return f
def split_measure(q,e,k,fixed):  # fixed: dict j->class mod q^j ; returns integer weights on Z/q^e, scale (q-1)^k q^(e-k)
    w={0:(q-1)**k*q**(e-k)}  # node at level 0 (class 0 mod 1)
    for j in range(1,e+1):
        nw={}
        for b,m in w.items():
            kids=[b+i*q**(j-1) for i in range(q)]
            if j<=k:
                f=fixed[j]
                if f in kids:
                    for c in kids: nw[c]=Fraction(0) if c==f else Fraction(m)/(q-1)
                else:
                    for c in kids: nw[c]=Fraction(m)/q
            else:
                for c in kids: nw[c]=Fraction(m)/q
        w=nw
    return w
def run(L,ks,trials,rng):
    fac=factor(L); assert len(ks)==len(fac)
    divs=[d for d in range(2,L+1) if L%d==0]
    fixedmods={q**j for (q,e),k in zip(fac,ks) for j in range(1,k+1)}
    bound=Fraction(1)
    S=Fraction(0)
    for (q,e),k in zip(fac,ks):
        F=sum(Fraction(1,(q-1)**j) for j in range(1,k+1)); G=Fraction(1,(q-1)**k)*sum(Fraction(1,q**i) for i in range(1,e-k+1))
        bound*=1+F+G; S+=F
    bound=bound-1-S
    worst=Fraction(0)
    for t in range(trials):
        comps=[];allfixed={}
        for (q,e),k in zip(fac,ks):
            if t==0: fx={j:(sum(q**i for i in range(j-1)) if j>1 else 0)%(q**j) for j in range(1,k+1)}  # chain-ish
            else: fx={j:rng.randrange(q**j) for j in range(1,k+1)}
            for j,a in fx.items(): allfixed[q**j]=a
            wq=split_measure(q,e,k,fx); comps.append((q**e,wq))
        # product weights on Z/L via CRT, as Fractions -> scale to integers
        x=np.arange(L); W=np.ones(L,dtype=object)
        for m,wq in comps:
            arr=np.array([Fraction(wq[r]) for r in range(m)],dtype=object); W=W*arr[x%m]
        tot=sum(W); mu=W/tot
        for d,a in allfixed.items(): assert all(mu[x%d==a]==0)
        s=Fraction(0)
        for d in divs:
            if d in fixedmods: continue
            s+=max(sum(mu[x%d==a]) for a in range(d))
        assert s<=bound, (L,t,s,bound)
        worst=max(worst,s)
    print(L,"k=",ks,"bound",float(bound),"max observed sum",float(worst),"trials",trials,"OK")
rng=random.Random(1)
for L,ks,tr in [(945,(1,0,0),5),(945,(3,1,1),20),(945,(2,1,0),20),(1575,(2,2,1),20),(3465,(2,1,1,1),15),(2835,(4,1,1),15),(4725,(3,2,1),10),(6615,(3,1,2),10)]:
    run(L,ks,tr,rng)
