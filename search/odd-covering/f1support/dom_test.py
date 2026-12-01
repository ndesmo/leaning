"""Float sanity test of the DP dominance lemma (A4-DP): with the same position-wise deltas,
U(S') <= U(S) when S' = {3,5,q_3..q_K} has q_i >= p_i, and for no-5 supports vs {3,7,11,..}.
usage: python dom_test.py cert.json ntrials"""
import json, sys, random
from fractions import Fraction as F
from f1dp import run
from sympy import primerange
c = json.load(open(sys.argv[1])); S0 = c["primes"]; ds = [F(d) for d in c["deltas"]]
U0 = run(S0, ds, c["start_name"], exact=False)
PR = list(primerange(7, 2000)); random.seed(1); worst = -1; bad = 0
for t in range(int(sys.argv[2])):
    K = len(S0)
    if t % 3 == 2:  # near-minimal: bump one tail prime to the next unused prime
        S = list(S0); i = random.randrange(2, K); nxt = [q for q in PR if q > S[i] and q not in S][0]
        S[i] = nxt; S = sorted(S); base = S0
    elif t % 3 == 0:
        rest = sorted(random.sample(PR[:random.choice([30, 60, 300])], K - 2)); S = [3, 5] + rest
        base = S0
    else:
        rest = sorted(random.sample(PR[1:random.choice([30, 60, 300])], K - 1)); S = [3] + rest
        base = [3] + PR[:K - 1]
    assert all(q >= p for q, p in zip(S, base))
    U = run(S, ds, c["start_name"], exact=False, caps={5: 1} if 5 in S else {})
    Ub = run(base, ds, c["start_name"], exact=False, caps={5: 1} if 5 in base else {})
    if U > Ub + 1e-12: bad += 1; print("VIOLATION", S, U, Ub)
    worst = max(worst, U - Ub)
print("trials", sys.argv[2], "violations", bad, "max U(S')-U(S_min)", worst, "U0", U0)
