"""INDEPENDENT verifier (shares no code with crit.py / gen_certs.py).
Checks a certificate file certs_*.json:
  (1) every odd L <= N with sigma(L) >= 2L appears in the file (independent numpy sigma sieve);
  (2) for each listed L: [q,e] list is the prime factorization of L, 0<=k<=e, and the exact rational
      value  prod_q T_q - 1 - sum_q F_q  is < 1, where
      F_q = sum_{j=1..k} (q-1)^-j,  T_q = 1 + F_q + (q-1)^-k * sum_{i=1..e-k} q^-i.
Usage: python verify.py certs_1.2e7.json [Nmax]   (Nmax = check range, default = smallest survivor - 1)
"""
import sys, json, numpy as np
from fractions import Fraction
cert=json.load(open(sys.argv[1]))
Nfile=cert["N"]; surv=cert["survivors"]
N=int(sys.argv[2]) if len(sys.argv)>2 else (min(surv)-1 if surv else Nfile)
assert N<=Nfile
# (1) sigma sieve over odd n<=N : index i <-> n=2i+1
M=(N+1)//2
sig=np.zeros(M,dtype=np.int64)
for d in range(1,N+1,2):
    # odd multiples of d: d*(2t+1) -> index (d*(2t+1)-1)//2 = (d-1)//2 + d*t
    sig[(d-1)//2::d]+=d
n=2*np.arange(M,dtype=np.int64)+1
need=set(int(x) for x in n[sig>=2*n] if x>1)
listed={c[0]:c[1] for c in cert["certs"]}
missing=sorted(x for x in need if x not in listed)
print("odd L<=%d with sigma>=2L: %d ; missing from certificate: %d"%(N,len(need),len(missing)))
assert not missing, missing[:10]
# (2) exact check of each certificate (only those <= N are needed)
def isprime(p): return p>1 and all(p%r for r in range(2,int(p**0.5)+1))
worst=Fraction(0); bad=0
for L,fac in cert["certs"]:
    if L>N: continue
    prod=1
    for q,e,k in fac:
        assert isprime(q) and q%2==1 and e>=1 and 0<=k<=e; prod*=q**e
    assert prod==L and len(set(q for q,_,_ in fac))==len(fac)
    P=Fraction(1); S=Fraction(0)
    for q,e,k in fac:
        Fq=sum(Fraction(1,(q-1)**j) for j in range(1,k+1))
        Gq=Fraction(1,(q-1)**k)*sum(Fraction(1,q**i) for i in range(1,e-k+1))
        P*=1+Fq+Gq; S+=Fq
    v=P-1-S
    if not v<1: bad+=1
    worst=max(worst,v)
print("certificates checked exactly; failures:",bad,"; max value:",worst,"=",float(worst))
assert bad==0
print("OK: no odd L <= %d admits a covering by distinct moduli >1 dividing L (given Lemma in SUMMARY.md)"%N)
