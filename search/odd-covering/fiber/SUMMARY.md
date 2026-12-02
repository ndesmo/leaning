# Fiber / coprime-split capacity (pass 1, 2026-11-30)

Lemma P (see ARGUMENT.md) [own argument, unreviewed]: for M = A·N with gcd(A,N) = 1, A, N > 1,
u(M) ≥ min_{u(A) ≤ s ≤ A, u(N) ≤ t ≤ N} (s·t − F_A(s)·F_N(t)), where F_X(s) = Σ_{x|X,x>1} min(s, X/x)
and u(M) is the minimum number of uncovered points of ℤ/M over choices of one class per divisor > 1.

Results: excludes every odd L ≤ 10⁵ (210 abundant candidates) and every odd L ≤ 10⁶ except
675675 [numerical: certificate checked by an independent script]. 32 survivors ≤ 10⁷ (search only).
This is superseded in range by Lemma A in ../lp (to 1.15·10⁷), but it is a different, deterministic
argument that may combine with Lemma A.

Reproduce: `python product.py 100000` (0.1 s) then `python check.py chain_1e5.csv certs_1e5.csv 100000`
(1.5 s, failures=0); `python product.py 1000000` then
`python check.py bulk/pchain_1000000.csv bulk/pcerts_1000000.csv 1000000` (9 min, failures=0).
Soundness tests: `python soundness.py 1 299 2` (bound ≤ exact u for all odd M ≤ 299), `python brute.py 315` (u = 74).
