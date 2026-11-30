# Minimum modulus of an odd covering: can DLLY's "≤ 9" become "≤ 7"? (pass 3, 2026-11-30)

**Goal:** rule out an odd distinct covering with no modulus in {3,5,7} (H7); weaker: H5 (no 3, 5),
H3 (3 not a modulus).

**Outcome: negative.** DLLY's scalar method (Thm 2.6 comparison, Lemma 2.8 recursion, Lemma 2.4
reference measures) gives float bound ≈ 1.14 for H7 (> 1); H5 ≈ 1.26; H3 ≈ 1.40. No certificate,
no exclusion claimed. [numerical: float model, not rigorous]

**Model:** `explore_mm.py` = `distortion/explore2.py` + arbitrary initial order + exact
subtraction of forbidden pure powers (m = 1) + "cond" mode (condition the p-coordinate on the
complement of pure p-power classes, Lemma 2.4; for p = 3, δ = 0 this is Lemma 2.12; γ₃ = 6/5 if 3
is not a modulus). Calibration: DLLY Prop 5.1 0.94286 (DLLY 0.94045); Prop 5.2 q = 11 0.99748
(DLLY 0.99377).

**Results:** {9} ∪ [15,∞) 1.060; H7 & no 11, 13 1.081; H7 & v₃ ≤ 2 1.083; H7 & no 11 1.106;
H7 1.142; H5 1.258; H3 1.396. Best order 3, 5, 11, 7, 13.

**Diagnosis** [own argument, unreviewed]: the modulus-9 class costs ≈ 0.118 (its density), and
the 11/13 stages add more; DLLY's q = 11 case already has 0.6% slack and H7 is a larger family.
Next: DLLY §3 joint comparison (density 1/(1−α) on fibres with α < δ) or §4.1 mod-3 branching with
Lemma 2.7 (care: induced coverings lose distinctness).

**Literature:** nothing stronger than "≤ 9" found (DLLY v1, whose ≤ 7 is squarefree-only;
erdosproblems #7 and forum; Hough–Nielsen 1703.02133; BBMST; 2026 arXiv).

**Reproduce** (from this directory): `python calib_51.py` (~1 min); `python calib_q11.py`;
`python h7_families.py` (~1 min); `python opt_mm.py H7 20000 10000` (~10 min/sweep).
