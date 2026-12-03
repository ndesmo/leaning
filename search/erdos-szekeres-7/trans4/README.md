# trans4: can a 4-point deletion kill all 6-cups in a D7-set? (pass 3, radical strategy)

D7-type set (Schroeder, sec. 1): no 5-cap, no convex 7-gon (so no 7-cup), and no point that both
ends a 5-cup and starts a 4-cap. E = last points of 6-cups; all are right roots (Lemma 4.1), so E
is a cup, |E| <= 6. Theorem 4.3 deletes E \ {e2} (or E when |E| <= 5).

Question: is there a rule deleting only 4 points of E (an "extra anchoring lemma")? Answer: no,
in the abstract signotope relaxation. Every rule "delete E minus {e_i, e_j}" (|E| = 6, all 15
pairs) and "delete E minus {e_j}" (|E| = 5, all 5 choices) has a D7-type counterexample.
Also the rule "delete F (6-cup first points) when |F| <= 4" cannot complement it: D7-type sets
with |E| = 5, |F| >= 5 (N = 14..20) and |E| = 6, |F| >= 5 (N = 16) exist.

Files
- `gen.py`   SAT encoder (menc.build mode D + exact E/F indicator vars + rank counter); run as
  `python gen.py N m keep seed out.json` (keep = 1-based positions in E kept, or `-`),
  env `TAU=5` adds tau >= 5, env `FMIN=5` adds |F| >= 5. Use an external `timeout`.
- `mkcert.py witness.json keep out.json` adds deleted set and a surviving 6-cup.
- `cert_check.py cert.json` independent checker from definitions (7-gon test by cup+cap on a
  common chord, unlike upper/check.py which uses Caratheodory 4-subsets).
- `ana.py` lists E, F, right roots, tau and working E-subset deletions.
- `realize.py` naive realizer (did not realize anything in 300 s; realizability open).
- `certs/E6_keep{ij}_N16.json` (|E| = 6, keeping e_i, e_j fails), `certs/E5_keep5_N14.json`
  (|E| = 5, no 4-subset of E is a transversal: ana.py shows none works),
  `certs/E6_F5_N16.json`, `certs/E5_F5_N15.json` (|F| >= 5).

Reproduce
    timeout 1200 python gen.py 16 6 2,3 0 w/x.json      # SAT in ~400 s
    python mkcert.py w/x.json 2,3 c.json && python cert_check.py c.json && python ../upper/check.py c.json
    python cert_check.py certs/E6_keep23_N16.json       # any stored certificate
    timeout 300 python gen.py 14 6 - 0 w/y.json         # UNSAT: |E| = 6 needs N >= 15 (UNSAT at 14)

tau >= 5 runs (`TAU=5 timeout 1800 python gen.py N m - 0 out.json`): N = 16, |E| = 5: UNSAT in
1677 s (abstract, unproofed pysat result). N = 16 |E| = 6 and N = 17..19 (|E| = 5, 6): timed out at
1800 s. Since |E| <= 4 gives tau <= 4 (delete E), tau <= 4 at N = 16 now hinges on |E| = 6.
