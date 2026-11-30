# Distortion method certificates (pass 1, 2026-11-30)

Uses the method of Dai–Li–Li–Yi (arXiv:2611.15110, §2), quoted in METHOD.md. Bounds are
[numerical: certificate checked by an independent script]; the four new families also rest on
four adaptations that are [own argument, unreviewed] (METHOD.md §2).

| family | verified bound on Σ L_p | outcome |
|---|---|---|
| 5 ∤ Q (DLLY §4.3 parameters) | 0.827236912 | reproduced (DLLY: 0.836491556) |
| 7 ∤ Q, 11 ∤ Q | 0.865317544 | excluded |
| 7 ∤ Q, 13 ∤ Q | 0.936056583 | excluded |
| 7 ∤ Q, v₃(Q) ≤ 2 | 0.936138979 | excluded |
| 7 ∤ Q, v₅(Q) ≤ 1 | 0.960561188 | excluded |
| 7 ∤ Q alone | ≈ 1.276 | fails |

Consequence: in an odd distinct covering, 7 | Q or 3³·5²·11·13 | Q.

Reproduce: `python cert_gen.py families/<name>.json` (about 2 min), then `python verify.py families/<name>.json`
(10–15 min), name ∈ {excl7_11, excl7_13, excl7_v3le2, excl7_v5le1, dlly_5_divides_Q_repro}.
Downloaded papers are in papers/ and gitignored.
