import itertools
from fractions import Fraction as F
def g(f,S):
    prod=F(1)
    for q,e in f.items():
        s=sum(F(1,q**j) for j in range(1,e+1))
        prod*= 1+F(q,q-1)*s if q in S else 1+s
    return prod-1-sum(F(1,p-1) for p in S)
f={3:3,5:2,7:1,11:1,13:1}
for k in range(0,6):
    for S in itertools.combinations(sorted(f),k): print(S, float(g(f,S)))
