# twocoord: two-coordinate (3×3 rook grid) split of K₃(6,1) — negative result

Angle: split C ⊆ F₃⁶ by two coordinates into 9 blocks A_ij ⊆ F₃⁴; a word (i,j,x) is covered by B₁(A_ij) in
H(4,3) or by x lying in one of the 4 rook-neighbour blocks. Lemmas and proofs: ARGUMENT.md.

## Results
| model | best bound it can give | status |
|---|---|---|
| block-local, u₄ (= max(0, 81−9m), Lemma 1) | 59 (ILP optimum) | [numerical] `agg.py` |
| one-coordinate g₅ (rows only), any valid g | ≤ 60 (ceiling, using heuristic upper bounds of g) | [numerical] `ceiling.py` |
| rows + columns g₅ + blocks u₄ | ≤ 60 (same ceiling, grid adds nothing) | [numerical] `ceiling.py` |
| rows/cols with per-column block-profile caps (exact h-tables) | ≤ 60 (explicit realising witness) | [numerical] `verify_ceiling.py` |
| multiplicity relaxation k:F₃⁴→Z, Σ_{y~x}k_y ≥ f(k_x) | ≤ 60 (witness `kvec60.txt`), CP-SAT LB 49 | [numerical] |

Values computed: u₄(m) = 81−9m exactly, m = 0..9 (CP-SAT optimal). g₅(m) = 243−11m proved optimal for
m ≤ 16 and m = 18; heuristic upper bounds g₅(17..27) ≤ 56,45,42,39,37,32,26,20,14,7,0 (annealing `gls.py`
and CP-SAT; CP-SAT lower bounds beyond the linear 243−11m were not obtained — it is too weak here).

## Verdict
Dead end. Every aggregate built on the two-coordinate grid has a ceiling of 60 — below the known 65
(Östergård–Wassermann) and far below 71. Reasons: (1) H(4,3) has a perfect code (tetracode), so the
block-local loss function is exactly linear and the block constraints sum to the sphere bound; (2) the
rook graph K₃□K₃ costs no excess for columns with k_x ≤ 1, so the grid accounting is also sphere-exact;
(3) all nonlinearity lives in the 5-dimensional slices (the one-coordinate decomposition already in the
literature), and the grid only adds how a slice's uncovered set splits across columns — which an explicit
realisable configuration at M = 60 shows is not restrictive. Beating 60 needs joint set-level consistency
across slices, which is the full problem (the LMT-scale ILP). Step 4 (exact SAT per profile) was not run:
with no aggregate profile excluded below 60 there is no small profile list to check, and CP-SAT cannot even
certify g₅(19) on this hardware in minutes.

Only rigorous structural by-product (Corollary 2a, own argument, unreviewed, elementary): for any covering
code with M ≤ 80 and any 4 coordinates, each of the ≥ 81−M words of F₃⁴ missed by the projection has its 8
neighbours' grid-sets covering all 9 cells, so some neighbour has ≥ 2 preimages.

## Reproduce (from this folder)
    python umin.py 4 0 12 30          # u4
    W=20 python umin.py 5 0 26 60     # g5 bounds (slow beyond m=16)
    python gls.py 17 27 150000        # g5 upper bounds (~10 min)
    python agg.py bulk/g5.txt         # aggregate ILPs with proven g5 lower bounds
    python ceiling.py                 # ceiling with g5 upper bounds
    python hls.py 6 6 8 14 14 12 30000  # finds a capped (6,6,8) row
    python kmult.py 150               # multiplicity relaxation
    python verify_ceiling.py          # checks both ceiling witnesses
