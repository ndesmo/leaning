# search/erdos-szekeres-7: ES(7) = 33 (Erdős #107, issue #194)

Journal: `notes/erdos-szekeres-7.md`. Abstract setting: rank-3 signotopes (orientation of each
sorted triple; at most one sign change on every 4-set); a convex k-gon is a p-cup and a q-cap with
common endpoints, p + q = k + 2.

| Folder | What | Result (pass 1, 2026-12-02) |
|---|---|---|
| `encode.py`, `solve.py` | baseline signotope CNF "N points, no convex k-gon" | ES(5)=9 reproduced (N=8 SAT, N=9 UNSAT, instant); N=16,k=6 SAT; **N=17,k=6 did not finish in 15 min** (too weak: Lean-verified encoding of Subercaseaux et al. takes 28 s) |
| `upper/` | Schroeder's M_n(a,b) quantities (max size, no n-gon, no a-cap, no b-cup) by SAT: `menc.py`, `run.py`, independent checker `check.py` | witnesses (checked): M7(5,6) ≥ 25, M7(6,6) ≥ 30, M7(5,7) ≥ 26, D7 ≥ 26 in `upper/certs/`. No UNSAT above sanity sizes |
| `decomp/` | Baek–Balko "decomposable" as a signotope predicate (all directions), samplers, independent brute-force checker | **negative:** maximum k-gon-free sets need not be decomposable (k=5: 886/2920 sampled 8-point sets fail in every direction; k=6: all 336 sampled 16-point sets fail). Geometric 8-point certificate: `decomp/realize_8_5_1_2.txt` |

Reproduce (each folder): `python run.py 30 7 6 6 M 600 1` then `python check.py certs/M_n7_a6_b6_N30.json` (upper/);
`python es_construction.py 6`, `python sample2.py 8 5 100000 1`, `python brute_check.py dir_8_5_1.txt 8 60`,
`python realize.py dir_8_5_1.txt 8 5 2` (decomp/). Sampled model files are gitignored (regenerate with the samplers).

Pass 2 (2026-12-02):

| Folder | What | Result |
|---|---|---|
| `upper/menc2.py`, `run2.py`, `cnc2.py` | point encoding + Schroeder Ferrers-state clauses + reflection lex-leader | sanity agrees with `menc.py`; M7(5,6) N=26 and M7(5,7) N=27 unfinished after ~64 min; see `upper/runs_pass2.md`. pysat cadical195 ignores `interrupt()`: wrap runs in a hard kill |
| `lateral/` | `tau.py` (SAT: 6-cup transversal number ≥ k), `tauchk.py` (independent brute force), `bridge66.py` | M7(5,7)-type 18-point witness with τ = 5; D7 16-point witness with τ = 4. Check: `python ../upper/check.py tau_M_a5_b7_N18_k5_L6.json; python tauchk.py tau_M_a5_b7_N18_k5_L6.json` |
| `review/ul_split_test.py` | random-set test of the U/L split claims | `python ul_split_test.py 1 1500`: 0 violations |

Pass 3 (2026-12-03):

| Folder | What | Result |
|---|---|---|
| `lp/` | IP over Schroeder's class sizes (Lemmas 5.3, 5.4, Cor. 5.5) | only C7 ≤ 50; C7 ≤ 49 needs (through-cup bound) + (5.4(iii) bound) ≤ 24. `python lp/ip.py`; `cd lp && python grid.py` |
| `trans4/` | 4-point E-subset deletion rules for D7 (see `trans4/README.md`) | all fail (certificates in `trans4/certs/`, `python cert_check.py certs/<f>.json`); τ ≥ 5 with \|E\| = 5 UNSAT at N = 16 (no proof file) |
| `holes/` | hole sets of 25-point M7(5,6) signotopes (`holeenum.py`, independent `check2.py`) | 1208 distinct hole sets: not rigid. Bulk output in `holes/bulk/` (gitignored; regenerate with `python holeenum.py enum 1 dump`) |

