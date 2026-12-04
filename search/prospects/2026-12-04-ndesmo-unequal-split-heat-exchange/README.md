# Counterflow heat exchange with pieces of unequal size

Code for the probe `prospects/2026-12-04-ndesmo-unequal-split-heat-exchange.md`. Needs Python 3
with `numpy`, `scipy` and `sympy`. Run from this folder (`structure.py` imports `split.py`).
Seeds are fixed in the scripts.

| Script | What it does | Arithmetic |
|---|---|---|
| `split.py [nmax]` | Maximises the transferred heat Q(h, c) of the grid protocol over the piece sizes (BFGS then Nelder–Mead, 12 starts) for m = n up to `nmax` (default 6) and four unequal (m, n); prints the equal-piece value beside the optimum | floating point |
| `structure.py` | Symmetry of Q under permutations of h, of c, and under exchanging h with c (exact rationals); random search for a split beating equal pieces; Robin Hood transfers (Schur-concavity); random contact sequences against the grid | exact for item 1, floating point otherwise |
| `closed_form.py` | Prints the heat R left in the hot pieces as a factored rational function for (m, n) = (1,2), (2,1), (2,2), (2,3) | symbolic |
| `schur_formula.py` | Tests the Schur-function formula for R at random rational points for eight (m, n) up to (4, 4) | exact rationals |

```
python split.py 6
python structure.py
python closed_form.py
python schur_formula.py
```

Runtimes were not measured; each finished within a few minutes on a laptop.
