"""Enumerate all integer weight distributions (A_5..A_8) of an additive (8,2^m,>=5) code D whose
MacWilliams dual distribution B (of C=D^perp, dim 16-m) is a nonnegative integer vector. Usage: python wd_enum.py m"""
import sys
from math import comb
from fractions import Fraction
n=8; m=int(sys.argv[1]); N=2**m-1
def K(w,j): return sum((-1)**s*3**(w-s)*comb(j,s)*comb(n-j,w-s) for s in range(w+1))
sols=[]
for a5 in range(N+1):
  for a6 in range(N+1-a5):
    for a7 in range(N+1-a5-a6):
      a8=N-a5-a6-a7; A={0:1,5:a5,6:a6,7:a7,8:a8}
      B=[Fraction(sum(A[j]*K(w,j) for j in A),2**m) for w in range(n+1)]
      if all(b>=0 and b.denominator==1 for b in B): sols.append(((a5,a6,a7,a8),[int(b) for b in B]))
for s in sols: print(s)
print(len(sols),'solutions')
