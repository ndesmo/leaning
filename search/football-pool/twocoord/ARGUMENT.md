# Two-coordinate split of K₃(6,1): lemmas

Notation. Write a word of F₃⁶ as (i, j, x) with (i, j) ∈ F₃² (the two split coordinates) and x ∈ F₃⁴.
For a code C put A_ij = {x : (i,j,x) ∈ C}, a_ij = |A_ij|, and, for x ∈ F₃⁴, P_x = {(i,j) : x ∈ A_ij}
(a set of cells of the 3×3 grid) and k_x = |P_x|. So Σ_ij a_ij = Σ_x k_x = |C| = M. The radius-1 ball of
(i,j,x) is {(i,j,y) : d(x,y) ≤ 1} (9 words) ∪ {(i',j,x), (i,j',x) : i' ≠ i, j' ≠ j} (4 rook neighbours).
"Rook-dominated": cell (i,j) is dominated by P if P contains (i,j) or a cell in the same row or column.

## Lemma 1 [own argument, unreviewed; values also [numerical], CP-SAT `umin.py 4 0 12`]
u₄(m) := min_{|S|=m} |F₃⁴ \ B₁(S)| = max(0, 81 − 9m).

Proof. |B₁(S)| ≤ 9|S| gives ≥. The tetracode T (9 words, minimum distance 3) is perfect in H(4,3):
for m ≤ 9 any m-subset of T has disjoint balls, so exactly 81 − 9m points are uncovered; for m ≥ 9 any
superset of T covers everything. ∎

Consequence. The block-local constraint "|U_ij| ≥ u₄(a_ij), U_ij ⊆ union of the 4 rook-neighbour blocks"
is linear in the block sizes. Summing 81 − 9a_ij ≤ Σ_{rook nbrs} a over the 9 blocks gives 729 − 9M ≤ 4M,
i.e. exactly the sphere bound M ≥ 57. The ILP over integer block sizes gives 59 [numerical, `agg.py`],
the 2-point gain being only an integrality artefact of the 3×3 grid.

## Lemma 2 (rook-excess identity) [own argument, unreviewed]
For each x, let d_x be the number of cells not rook-dominated by P_x, and let r_x = 5k_x − 9 + d_x
(the rook excess at x: number of rook coverings of the 9 words (·,·,x) beyond the first). Then
r_x ≥ 0, with r_x = 0 when k_x ∈ {0,1}, r_x ≥ 2 when k_x = 2 (2 for non-attacking, 3 for attacking
rooks), r_x ≥ 6 when k_x ≥ 3. Moreover the cells not rook-dominated at x must be covered from inside the
block, i.e. ⋃_{y ~ x} P_y ⊇ (cells not dominated by P_x), where y ~ x is adjacency in H(4,3).

Proof. k rooks on a 3×3 rook graph cover 5k closed-neighbourhood slots; the number of distinct cells
dominated is 9 − d_x, so overcount is 5k − (9 − d_x). Undominated counts: k=0: 9; k=1: 4 (the 2×2 grid
avoiding its row and column); k=2: 1 if non-attacking, 2 if attacking; k=3: ≥ 0. A word (i,j,x) not
rook-dominated is covered only by some (i,j,y), y ~ x, i.e. (i,j) ∈ P_y. ∎

Corollary 2a. If x is not in the projection of C to the 4 non-split coordinates (k_x = 0), then the 8
neighbours y of x satisfy ⋃ P_y = whole grid, so Σ_{y~x} k_y ≥ 9 and some neighbour has k_y ≥ 2
(costing rook excess ≥ 2 there). In particular no covering code has an injective projection onto
some 4 coordinates unless every x is hit, i.e. M ≥ 81. Hence every code with M ≤ 80 — in particular
every 71- or 72-code — has, for every 4-set Q of coordinates, at least 81 − M ≥ 9 words of F₃⁴ outside its
projection and a word with ≥ 2 preimages adjacent to each of them.

Remark (why this is still sphere-level). Summing Lemma 2 over x: total excess
13M − 729 = Σ_x r_x + (8M − Σ_x d_x) + (internal over-coverage), an identity. With k_x ∈ {0,1}
for all but few x the rook excess is 0, and all needed excess (194 at M = 71) must come from internal
(H(4,3)) over-coverage; the aggregate counts by themselves never force more than the sphere bound.
The multiplicity-vector relaxation (k: F₃⁴ → Z≥0, Σ_{y~x} k_y ≥ f(k_x), f = 9,4,1,0) is solved in
`kmult.py`; see SUMMARY.md for its value.

## Lemma 3 (ceiling of every slice-local aggregate model) [numerical, checked by `verify_ceiling.py`]
Let a "slice-local model" be any argument that uses only: (i) the block sizes a_ij; (ii) for each block,
|U_ij| ≥ u₄(a_ij) and |U_ij| ≤ Σ(rook-neighbour sizes); (iii) for each row (resp. column) slice ⊆ H(5,3),
that it is realisable by an actual word set with that block profile whose per-block uncovered counts are
at most the sizes of the two other blocks of the same column (resp. row). Then no such model proves more
than M ≥ 60, because the grid
    A = [[6,6,8],[8,6,6],[6,8,6]]   (M = 60)
satisfies all of it: (ii) by direct check; (iii) by the explicit 20-word set
S = {8,13,36,52,57,74,96,100,110,129,142,149,162,185,191,193,195,206,226,240} ⊆ F₃⁵
(top coordinate = block index), profile (6,6,8), per-block uncovered (14,14,12), which matches every row and
column of A up to a cyclic shift, with the caps met. In particular the one-coordinate function g(m) = min
uncovered in H(5,3), and its refinement by block profile with per-column caps, are both satisfied at M = 60.

## Lemma 4 (ceiling of the multiplicity relaxation) [numerical, checked by `verify_ceiling.py`]
The vector k in `kvec60.txt` (81 entries, index = base-3 word of F₃⁴, coordinate 0 least significant) has
Σk = 60 and Σ_{y~x} k_y ≥ f(k_x) for every x (f = 9,4,1,0,…). Hence Lemma 2 / Corollary 2a in aggregate
form cannot prove more than M ≥ 60. (CP-SAT lower bound for this relaxation only reached 49.)
