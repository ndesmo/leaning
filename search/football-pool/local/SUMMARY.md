# local/: excess counting as an LP/ILP over local configurations (pass 1, 2026-12-03)

Radical strategy. Verdict: **dead end**. The best rigorous bound is 59 at n = 6 (25 at n = 5,
where the true value is 27), below the published 65 and 71. Bounds assume that CP-SAT and HiGHS
report optimality correctly; no certificates. Lemmas B, C, D: `ARGUMENT.md` [own argument,
unreviewed].

| model | n=4 | n=5 | n=6 |
|---|---|---|---|
| symmetric LP relaxation (sphere bound) | 9 | 23 | 57 |
| B: Delsarte LP + radius-1 local-type LP (`delsarte_local.py`) | 9 | 23 | 57 |
| C: subcube aggregation ILP (`subcube_ilp.py n k`) | 9 | 25 | 59 |
| D: multi-scale aggregation (`multiscale_ilp.py n k dmax`) | 9 | 25 | 59 (k=2: in [59, 61], not finished) |

Why it died: a fractional perfect code satisfies every radius-1 local constraint and Delsarte
(model B). Models C and D gain only from integrality, because they count neighbouring codewords
without placing them on the uncovered words. Putting positions back gives the original ILP.

Rerun (from `local/`):

    python delsarte_local.py 6
    python subcube_ilp.py 6 3 300
    python multiscale_ilp.py 5 2 4 120
    python u5_bounds.py 30 26
    USE_U5=1 python multiscale_ilp.py 6 3 5 200
