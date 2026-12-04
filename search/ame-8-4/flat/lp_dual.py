"""MacWilliams LP for an F2-linear (additive) code D over the alphabet F2^2 (=GF(4) as F2-space),
length 8, |D|=2^m, all nonzero words of pair-weight >= d. Its dual C (dim 16-m) must have B_w>=0.
Usage: python lp_dual.py m d"""
import sys, numpy as np
from math import comb
from scipy.optimize import linprog
n=8; m=int(sys.argv[1]); d=int(sys.argv[2])
def K(w,j): return sum((-1)**s*3**(w-s)*comb(j,s)*comb(n-j,w-s) for s in range(w+1))
# variables A_d..A_n >=0 ; sum = 2^m-1 ; B_w = (1/2^m)(K(w,0)+sum_j A_j K(w,j)) >= 0 for w=1..n
J=list(range(d,n+1))
Aeq=[[1]*len(J)]; beq=[2**m-1]
Aub=[[-K(w,j) for j in J] for w in range(1,n+1)]; bub=[K(w,0) for w in range(1,n+1)]
for obj in [np.zeros(len(J))]:
    r=linprog(obj,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*len(J),method='highs')
    print('m=%d d=%d LP feasible:'%(m,d),r.status==0, r.x if r.status==0 else r.message)
