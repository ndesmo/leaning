# Independent check (pass-17 reviewer) of Theorem 4's classification on the analogue H = Z4 x Z9
# (p=2, q=3).  Shares no code with pass14_struct.  Tiling criterion: B (+) C = H iff |B||C|=36 and
# every character order d != 1 is a zero of B^ or C^; so complements depend only on zero signatures.
import itertools, numpy as np
from math import gcd
P,Q=2,3; MP,MQ=4,9; N=36
def ordm(x,m): return m//gcd(x,m)
divs=sorted({ordm(u,MP)*ordm(v,MQ)//gcd(ordm(u,MP),ordm(v,MQ)) for u in range(MP) for v in range(MQ)})
rep={}
for u in range(MP):
    for v in range(MQ):
        a,b=ordm(u,MP),ordm(v,MQ); d=a*b//gcd(a,b); rep.setdefault(d,(u,v))
D=[d for d in divs if d!=1]
pts=[(a,b) for a in range(MP) for b in range(MQ)]
idx=[(a,b) for (a,b) in pts if (a,b)!=(0,0)]
w=np.array([[np.exp(2j*np.pi*(u*a/MP+v*b/MQ)) for (a,b) in pts] for d,(u,v) in sorted(rep.items()) if d!=1])
def sig(S):
    vec=np.zeros(N); 
    for (a,b) in S: vec[a*MQ+b]=1
    vals=w@vec
    return frozenset(d for d,val in zip(D,vals) if abs(val)<1e-9)
def periodic(S):
    s=set(S)
    for g in [(2,0),(0,3)]:
        if all(((a+g[0])%MP,(b+g[1])%MQ) in s for (a,b) in s): return True
    return False
def cshape(S):
    if len({b%Q for a,b in S})!=1: return False
    rows={}
    for a,b in S: rows.setdefault(b,set()).add(a%P)
    return all(len(r)==1 for r in rows.values())
def dshape(S):
    if len({a%P for a,b in S})!=1: return False
    cols={}
    for a,b in S: cols.setdefault(a,set()).add(b%Q)
    return all(len(c)==1 for c in cols.values())
bysig={}
for comb in itertools.combinations(idx,5):
    S=((0,0),)+comb
    bysig.setdefault(sig(S),[]).append(S)
full=frozenset(D)
print("signatures",len(bysig),"sets",sum(map(len,bysig.values())))
bad=0; stats={}
for sb,Bs in bysig.items():
    aper=[B for B in Bs if not periodic(B)]
    if not aper: continue
    comps=[sc for sc in bysig if (sb|sc)==full]
    if not comps: continue
    Sp=tuple(sorted(d for d in sb if d in (2,4,3,9)))
    f12,f18=(12 in sb),(18 in sb)
    for sc in comps:
        for C in bysig[sc]:
            if not periodic(C): bad+=1; print("BOTH APERIODIC",aper[0],C)
            c,dd=cshape(C),dshape(C)
            key=(Sp,f12,f18)
            st=stats.setdefault(key,{"naper":0,"C":0,"D":0,"P":0,"other":0,"pper":0,"qper":0})
            if c and dd: st["P"]+=1
            elif c: st["C"]+=1
            elif dd: st["D"]+=1
            else: st["other"]+=1
    for key in [(Sp,f12,f18)]:
        if key in stats: stats[key]["naper"]+=len(aper)
for k,v in sorted(stats.items()): print(k,v)
print("both-aperiodic pairs:",bad)
