import sys, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
def divisors(n): return [d for d in range(2,n+1) if n%d==0]
def lp(L, assign):
    D=divisors(L); R=[d for d in D if d not in assign]
    cov=np.zeros(L,bool)
    for d,a in assign.items(): cov[a::d]=True
    U=np.nonzero(~cov)[0]; n=len(U)
    if n==0: return None,0,U,R
    m=len(R); rows=[];cols=[];vals=[];r=0
    idx={x:i for i,x in enumerate(U)}
    for j,d in enumerate(R):
        for a in range(d):
            pts=U[U%d==a]
            for x in pts: rows.append(r);cols.append(idx[x]);vals.append(1.0)
            rows.append(r);cols.append(n+j);vals.append(-1.0); r+=1
    A=sp.csr_matrix((vals,(rows,cols)),shape=(r,n+m))
    c=np.r_[np.zeros(n),np.ones(m)]
    Aeq=sp.csr_matrix(np.r_[np.ones(n),np.zeros(m)][None,:])
    res=linprog(c,A_ub=A,b_ub=np.zeros(r),A_eq=Aeq,b_eq=[1],bounds=(0,None),method='highs')
    return res.fun,n,U,R
L=int(sys.argv[1])
for assign in [{3:0},{3:0,5:0,7:0},{3:0,5:0,7:0,9:3},{3:0,5:0,7:0,9:1},{3:0,5:0,7:0,9:1,27:2}, {3:0,5:0,7:0,9:1,15:1}]:
    v,n,U,R=lp(L,assign); print(assign,n,v)
