# Per-prime-power analysis: fix classes for moduli q^j (j in B), configs up to affine maps of Z/q^e,
# min over measures mu on uncovered set U_q of F = sum_{j in B} max_b mu(b mod q^j), G = sum_{j notin B} max_b mu(...)
import itertools, sys, numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
def configs(q,e,B):
    n=q**e; units=[u for u in range(1,n) if u%q]
    seen=set(); out=[]
    for tup in itertools.product(*[range(q**j) for j in B]):
        if tup in seen: continue
        out.append(tup)
        for u in units:
            for t in range(n): seen.add(tuple((u*a+t)%(q**j) for a,j in zip(tup,B)))
    return out
def minF(q,e,B,conf,lam=1.0):
    n=q**e; cov=np.zeros(n,bool)
    for a,j in zip(conf,B): cov[a::q**j]=True
    U=np.nonzero(~cov)[0]; m=len(U)
    # vars: mu (m), M_j (e)
    rows=[]; 
    for j in range(1,e+1):
        for b in range(q**j):
            r=np.zeros(m+e); r[:m]=(U%(q**j)==b); r[m+j-1]=-1; rows.append(r)
    c=np.r_[np.zeros(m),[1.0 if j in B else lam for j in range(1,e+1)]]
    res=linprog(c,A_ub=np.array(rows),b_ub=np.zeros(len(rows)),A_eq=np.r_[np.ones(m),np.zeros(e)][None,:],b_eq=[1],bounds=(0,None),method='highs')
    Mj=res.x[m:]
    return sum(Mj[j-1] for j in B), sum(Mj[j-1] for j in range(1,e+1) if j not in B), m
if __name__=="__main__":
    for q,e in [(3,1),(3,2),(3,3),(3,4),(5,1),(5,2),(5,3),(7,1),(7,2),(11,1),(13,1)]:
        B=list(range(1,e+1)); cs=configs(q,e,B)
        vals=[(minF(q,e,B,c)[0],c) for c in cs]
        w=max(vals)
        print(q,e,"#configs",len(cs),"worst minF",w[0],"conf",w[1], "uniform-fix-prime F+G", sum(1/((q-1)*q**(j-1)) for j in range(1,e+1)))
