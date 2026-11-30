# Reproduction

Probe report: `prospects/2026-11-29-ndesmo-coprime-schur-multiplier.md`.
`gamma2.py` needs numpy and cvxpy (with the Clarabel solver); `bounds.py` needs numpy only.

```
python gamma2.py 16 32 64 100 150 200    # coprimality matrix (the default) at these sizes n
python gamma2.py coprime 10 30 100       # the same, with the kind named: coprime, divides or tri
python bounds.py                         # the two bounds used in the report
```

- `gamma2.py` computes the Schur multiplier norm gamma_2 of an arithmetic 0/1 matrix of size n (coprimality,
  divisibility or triangular) by semidefinite programming. Floating point, solver tolerance
  about 1e-6: every value is [numerical].
- `bounds.py` checks the two bounds in exact integer arithmetic, plus one numpy check: the
  lower bound from the trace norm of Kneser (disjointness) submatrices, and the upper bound
  max 2^omega(i) from the squarefree-divisor factorization.
