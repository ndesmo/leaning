# Exact joint core on ℤ/9 × ℤ/5 × ℤ/7 for v3 ≤ 2 ∧ v5 ≤ 1 (pass 5, 2026-11-30)

Method (`ARGUMENT.md`, [own argument, unreviewed]):
- An arbitrary measure μ on ℤ/315.
- Higher 7-adic digits form a distortion stage "7+"; the stages p ≥ 11 are DLLY scalar stages.
- The core supplies the exact worst-case profile π_u(k) = max_A E_μ(Y_A(u) − k)_+.
- The total is convex in μ, so μ is chosen by a cutting-plane LP (HiGHS).

Numbers [float, not rigorous]:

| quantity | value |
|---|---|
| scalar DLLY bound for the family | ≈ 1.425 |
| floor: tail p ≥ 11 with 3, 5, 7 uniform, no core cost | 0.501 |
| joint, all core classes through 0 | 0.893 |
| joint, max-cover configuration (241/315 cells covered) | LP lower bound 1.204 for the best μ |

Max-cover configuration: r3=2, r9=1, r5=0, r15=6, r45=4, r7=5, r21=9, r63=16, r35=13, r105=3,
r315=18. The LP cuts are real adversary choices A, so 1.204 is a genuine lower bound for this
method against that configuration.

Verdict: negative. The joint core gains at most about 0.22 over scalar stages 3, 5 and 7. The
tail p ≥ 11 alone uses half the budget, and its cost is very convex in the overlap count
(t(1..5) = 0.019, 0.17, 0.59, 1.41, 2.49).

Reproduce: `python floor.py`; `python baseline.py` (11 min); `python maxcover.py`;
`python solve2.py mc1 0.3` (8 min, gives 1.204); `python run_var.py <mc1|chain0> <δ7+> <d0> <iters>`.
