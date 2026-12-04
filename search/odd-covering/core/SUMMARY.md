# Reversed order and exact 3·5 core, aimed at 7 | Q (pass 3, 2026-11-30)

**Verdict: negative.** [numerical: float, not rigorous]
- Reversed stage order is legitimate (DLLY §2.1 allows any fixed order) but useless: stage p is
  bounded through X = ∏ D_q over earlier primes, so putting 3, 5 last makes the cost grow like
  log P (`reversed.py`, 7 ∤ Q, all primes 11..P: P = 10² → 1.17, 10³ → 2.43, 10⁷ → 12.33).
- Exact 3·5 core first, distortion for p ≥ 11 after: the 7 ∤ Q family costs ≥ 1.1686 at every
  (γ₃, γ₅) grid point (min at (1, 1.27)); a monotone box bound gives ≥ 1.025 on [1,3]². The
  current method gives 1.276, so an exact core gains ≤ ~0.1. The bottleneck is F (stages p ≥ 11),
  0.435 even with 3, 5 uniform.

**Core game** (`core.py`): adversary picks one class per modulus 3^i 5^j; we pick μ on
ℤ/3^a × ℤ/5^b with geometric caps γ₃ 3^-i, γ₅ 5^-j. Closed form [own argument, unreviewed]: each
fibre costs (1 − γ₅u)₊ and V = γ₃ × mean of the cheapest 1/γ₃ fraction of fibre costs; it equals
the full LP in the self-test. Consequence: distortion at 5 is exactly optimal on fibres with
disjoint classes; Thm 2.6 conditioning at 3 is tight for nested chains.
Checking: `verify_core.py` (no shared code; CRT on ℤ/2025 + HiGHS LP from definitions) agrees on
all 66 points within 9·10⁻⁷. V values are adversary lower bounds at a = 4, b = 2.

**Not tried:** tree-cap profiles; a joint (3,5) 2-D Thm 2.6; DLLY §3 joint comparison.

**Reproduce** (from this directory): `python reversed.py`; `python core.py 2 2`;
`python adv.py 4 2 3000` (~5 min); `python adv_extra.py 4 2`;
`python verify_core.py certs/adv_4_2.json 4 2`; `python verify_core.py certs/advx_4_2.json 4 2`;
`python F_grid2.py; python F_grid3.py; python F_more.py` (~30 s/cell); `python table.py`.
