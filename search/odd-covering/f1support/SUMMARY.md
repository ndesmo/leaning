# F1 on finite prime supports (pass 6, 2026-12-01)

Family F1 = {v3(Q) ≤ 2, v5(Q) ≤ 1}. Density DP (`../omega/DENSITY.md` §2) with caps v3 ≤ 2, v5 ≤ 1,
restricted to finite prime supports.

**Result R6.** Every odd distinct covering has 27 | Q, or 25 | Q, or ω(Q) ≥ 31.
[numerical: exact-rational certificates checked by an independent script; conditional on the
unreviewed lemmas below]. For 27 ∤ Q and 25 ∤ Q this gives Q ≥ 3·5·…·131 ≈ 2.6·10⁵⁰.
It does **not** give "27 | Q or 25 | Q" with Schroeder's ω ≥ 9: a finite support only raises ω.

## Method (`f1dp.py`)
- DENSITY §2 DP with: w_5 = 1/5 and T_5 ≤ 1 at 5; 3-adic start law D3 = (2/5, 2/5, 1/5) (γ3 = 9/5,
  METHOD §2 step 1 with h = 2); ϑ = 1/c at every stage.
- Reproduces pass 4 with no caps and γ3 = 2 (0.9984186611; plain 1.0026044579).
- Lemma C1's start (1/2, 1/4, 1/4) is worse (0.636 vs 0.616 at k = 9); U is linear in the start law.

## Numbers (U, γ3 = 9/5, optimised δ)
| k | S | U |
|---|---|---|
| 9 | {3..29} | 0.6161 |
| 10 | {3..31} | 0.6620 |
| 11 | {3..37} | 0.6961 |
| 26 | {3..103} | 0.96586 |
| 27 | {3..107} | 0.97432 (exact, verified) |
| 28 | {3..109} | 0.98293 (exact, verified) |
| 29 | {3..113} | 0.99130 |
| 30 | {3..127} | 0.9979266527484212 (certificate) |
| 31 | {3..131} | 1.00430 (fails on the δ grid) |
| 30, no 5 | {3,7,…,131} | 0.35753 (certificate) |

## Argument for K = 30
1. An F1 covering with ω ≤ 30 has 3 | Q; pad the support with unused primes to a 30-set S ∋ 3 (A3-DP).
2. If 5 ∈ S, S is dominated by {3..127} (5 capped, in position 2 in both). If 5 ∉ S, by
   {3,7,…,131} (A4-DP).

## Dependencies (all unreviewed)
- DLLY Lemma 3.2, Thm 2.6, Cor 2.13 (preprint); DENSITY §2 (scalar-state reduction, exponent
  truncation); METHOD §2 steps 1–2 (γ3 = 9/5 under v3 ≤ 2, capped T).
- A3-DP (new): padding only enlarges U (F increasing in the weights).
- A4-DP (new, load-bearing): V_p(x) = g(a) + max(E_κ W(x(1+T)), E_c W(x(1+T)) − (c−κ)ϑ); by
  backward induction V is increasing in x, monotone in W, nonincreasing in p at fixed position.
  Float-tested only (`dom_test.py`, 300 supports, 0 violations).

## Reproduce (from this folder)
```
python check_f1.py certs/F1_k30_3to127.json certs/no5_K30.json   # independent checker, both VERIFIED
python opt.py <S> g95 [--init=...]                                # float δ search (~25 min at k = 29)
python dom_test.py certs/F1_k30_3to127.json 300
```
`make_cert.py` writes certificates from (S, δ list, start law); the k = 30 δ are the k = 29 optimum
with 1/2 appended. sha256:
- certs/F1_k30_3to127.json 6cc3aebd98a37645d80ef7e58dc46b380059e8b3f542d981fc7ae04039bd2b2d
- certs/no5_K30.json 0497a918dbf4699ca8d8fc27991d2f0688d5d31875a3eb4b342b2080c70e34bf

Optimiser logs are in `bulk/` (gitignored).
