"""Test (1): cost of the REVERSED order (large primes first, 5 and 3 last) in the 7 not| Q family,
assuming every prime 11 <= q <= P divides Q (unbounded exponents).  Float, exploration only.
Stage p sees X = prod_{q processed before p} D_q, D_q = T_q+1, P(T_q>=e) = c_q q^-e.
Lower bound on the stage bound for ANY delta in [0,1/2]: c E(wX - delta)_+ >= (wEX - delta)/(1-delta)
>= min(wEX, ...) ; we report the exact first-moment lower bound min_delta max(0,(wEX-delta)/(1-delta))
and an upper estimate using the exact distribution (Monte Carlo) with delta=1/4."""
import numpy as np, sys
sys.path.insert(0,'../distortion'); import explore2 as E
def run(P, delta=0.25):
    c=1/(1-delta)
    pr=[int(p) for p in E.PR if 11<=p<=P][::-1] + [5]  # 3 handled by conditioning, gamma3=2, put first? no: last
    logEX=0.0; lb=0.0
    for p in pr:
        w=1/(p-1)
        EX=np.exp(logEX)*(1+2/(3-1))  # 3-coordinate (gamma3=2, processed first by conditioning) multiplies everything
        m=w*EX
        lb_p=max(0.0, min((m-d)/(1-d) for d in np.linspace(0,0.5,51)))
        lb+=lb_p
        logEX+=np.log1p(c/(p-1))
    return lb, w*EX
for P in [100,1000,10**4,10**5,10**6,10**7]:
    lb,last=run(P)
    print('P=%g  sum of first-moment lower bounds = %.3f   w5*E X at final p=5 stage = %.3f'%(P,lb,last),flush=True)
