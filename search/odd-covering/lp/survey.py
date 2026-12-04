# Closed-form survey: for odd L, test g(S) < 1 for subsets S of primes of L (uniform measure on U after fixing a_p=0, p in S).
import sys, itertools
from fractions import Fraction as F
N=int(sys.argv[1])
spf=list(range(N+1))
for i in range(2,int(N**.5)+1):
    if spf[i]==i:
        for j in range(i*i,N+1,i):
            if spf[j]==j: spf[j]=i
def fac(n):
    f={}
    while n>1:
        p=spf[n]; f[p]=f.get(p,0)+1; n//=p
    return f
def g(f,S):
    prod=1.0
    for q,e in f.items():
        s=(1-q**-e)/(q-1)
        prod*= 1+(q/(q-1))*s if q in S else 1+s
    return prod-1-sum(1/(p-1) for p in S)
abund=0; surv=[]
for L in range(3,N+1,2):
    f=fac(L)
    if g(f,())<1: continue
    abund+=1
    ps=sorted(f)
    best=min(g(f,S) for k in range(1,len(ps)+1) for S in itertools.combinations(ps,k))
    if best>=1: surv.append((L,best))
print("odd L<=N with sum 1/d>=1:",abund,"survivors of single uniform-after-fixing-primes test:",len(surv))
print(surv[:40])
