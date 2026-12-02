# Exponent-cap families with 7 allowed (pass 5, 2026-11-30)

Target: exclude F1 = {v3(Q) ≤ 2, v5(Q) ≤ 1} (7 allowed). Together with the pass-1 exclusion
(7∤Q ∧ v3 ≤ 2), that would give "27 | Q or 25 | Q". Method: the DLLY scalar distortion
certificates in `../distortion/`, with δ optimised.

| family | bound | status |
|---|---|---|
| F1, γ3 = 9/5 | 1.421504168 (cert_gen exact upper 13111061797063849943/2^63) | verify.py: NOT VERIFIED (≥ 1) |
| F1, Lemma C1 profile (1/2, 1/4) | 1.3912 | float |
| F2 (v3 ≤ 2), γ3 = 9/5 / Lemma C1 | 1.7575 / 1.7189 | float |
| F3 (v5 ≤ 1), γ3 = 2 | 1.8655 | float |

- Where F1's cost goes: stage 5 costs 0.198, stage 7 costs 0.246, all p ≤ 50 together ≈ 0.99, 50 < p ≤ 2000 adds 0.34.
- Lemma C1 (`ARGUMENT.md`, [own argument, unreviewed]): the optimal starting measure on ℤ/9 under v3 ≤ 2. It gains 0.03.
- Remark C2: deleting the mod-5 class first is the same as the ordinary stage 5.

Verdict: negative, a gap of 0.39. Parameter tuning cannot close it.

Reproduce (from this directory):
```
PYTHONPATH=../distortion python ../distortion/opt_fam.py excl_v3le2_v5le1 "" 3:2,5:1 20
python ../distortion/cert_gen.py families/excl_v3le2_v5le1.json   # TOTAL 1.4215 FAIL
python ../distortion/verify.py families/excl_v3le2_v5le1.json     # NOT VERIFIED
python explore_caps.py families/excl_v3le2_v5le1.json             # Lemma C1 profiles
```
