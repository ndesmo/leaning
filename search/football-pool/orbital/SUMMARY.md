# orbital: orbital-shrinking integer relaxations (pass 4, radical)

Date 2026-12-04. Verdict: dead as a route to n = 6. Best bound from any solved instance at n = 6 is
59 (below the positionless cap 61). All numbers [numerical, uncertified].

## Method
For a subgroup G of Aut(H(n,3)), z_O = |C ∩ O| per orbit; minimise Σz subject to
Σ_{O'} c(O,O') z_{O'} ≥ |O|, z_O ∈ {0..|O|}, where c(O,O') = |B(v) ∩ O| for v ∈ O' (asserted constant).
- The G-symmetric LP equals the full LP (22.09 at n = 5, 56.08 at n = 6); gains come only from integrality.
- Translations by a subspace L give a weighted covering problem on F₃ⁿ/L; a coordinate L gives exactly
  the Östergård–Blass covering systems (LMT's first stage) [own argument, unreviewed].
- Monotone: G₁ ≤ G₂ ⇒ bound(G₁) ≥ bound(G₂). Small groups are strong but as hard as the original.
- Symmetry breaking for translation groups: z of the orbit of 0 is maximal (valid: F₃ⁿ acts transitively on cosets).

## Results
n = 5 (true 27): lines L = ⟨e₅⟩ (order 3, 81 orbits) ≥ 26 (CP-SAT INFEASIBLE at ≤ 25, 249 s; HiGHS did
not confirm in 360 s); 2-dim coordinate L: 25 (OPTIMAL, HiGHS agrees); other 2-, 3-dim L: 23–25;
coordinate cycles: 24; small non-translation groups stuck at ≥ 23; joint quotients linked by marginals: 25.

n = 6 (LP 56.08): 2-dim coordinate L ≥ 59 (infeasible at 58 in CP-SAT and the independent HiGHS checker);
3-dim coordinate L: 59; 2-dim L plus a swap/negation/3-cycle: 59; random 3-dim L: 57–58; 4-dim L: 57–59;
S₆: 58; larger groups: 57–58; all 20 three-coordinate quotients jointly: 59; lines ⟨e₆⟩: unresolved
(Σz ≤ 59 UNKNOWN at 240 s).

The only sweet spot is orbits of size 3 (coordinate lines): "3z_u + Σ_{v~u} z_v ≥ 3, z_u ∈ {0..3}" on
F₃^{n−1}. It beats positionless models at n = 5 (26 vs 25) but is a forget-one-coordinate relaxation,
expected far below 71 at n = 6.

## Checks
`check.py` (independent: group by closure, orbits as sets, c by Hamming distance, HiGHS) agreed on 25
(n = 5), 59 and 58 (n = 6). `check_feas.py` confirmed n = 6 2-dim coordinate L infeasible at 58.

## Rerun
```
python orbital.py 5 "T:0,0,0,0,1;T:0,0,0,1,0" 30
python sweep_trans.py 5 2 30
python sweep_rand.py 6 3 300 30 4
python run_list.py 6 groups6.txt 30 bulk/groups6.jsonl 4
python quot1.py 5 "T:0,0,0,0,1" 25 300 10                  # INFEASIBLE (lines, n=5, >= 26)
python quot1.py 6 "T:0,0,0,0,0,1;T:0,0,0,0,1,0" 58 300 10  # INFEASIBLE
python joint.py 6 3 120 8                                  # 59
python check.py 6 "T:0,0,0,0,0,1;T:0,0,0,0,1,0;T:0,0,0,1,0,0" 59
python check_feas.py 6 "T:0,0,0,0,0,1;T:0,0,0,0,1,0" 58 120
```
Generators: `T:` translation, `C:i,j,k` coordinate cycle, `N:i,..` negation, `S:i,a,b` symbol swap;
`|` composes inside a generator, `;` separates generators.
