"""Soundness test: product-lemma LB(M) <= exact brute-force u(M) for all M in a range."""
import sys, time
import product as P, brute as B
P.SPF = P.sieve_spf(10**4)
lo, hi = int(sys.argv[1]), int(sys.argv[2])
bad = 0; n = 0; tight = 0
step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
for M in range(lo, hi + 1, step):
    lb = P.LB(M)[0]
    t0 = time.time()
    u, _ = B.run(M)
    n += 1; tight += (lb == u)
    if lb > u:
        bad += 1; print("VIOLATION", M, lb, u, flush=True)
print(f"checked M={lo}..{hi}: {n} values, violations={bad}, tight={tight}")
