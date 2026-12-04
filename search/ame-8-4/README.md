# search/ame-8-4 — AME(8,4) (issue #196, notes/ame-8-4.md)

| Dir / file | What | Result |
|---|---|---|
| `pair_shadow_lp.py` | 16-qubit pair-refined Rains shadow LP | feasible (entry 1) |
| `gf4_graph_search.py`, `check_gf4_graph.py` | GF(4) graph-state search | unfinished; superseded by Ball–Moreno–Simoens |
| `sdp/ame_sdp.py` | Munné–Nemec–Huber level-3 SDP, 97 vars | AME(8,4) feasible (entry 1) |
| `sdp/ame_sdp2.py`, `build_cache.py`, `probe_par.py`, `results2.txt`, `probe_*.txt` | + Schrijver complement, marginal-projector equalities, rigidity probe | still feasible, not rigid (entry 2) |
| `numerics/ame_opt.py` | L-BFGS on 35-cut defect | fails at AME(5,4) |
| `bilayer/` | damped polar iteration, bilayer seeds, independent checker `check_ame.py` | fails at AME(5,4), AME(6,4) (entry 2) |
| `symmetry/` | leg-permutation cut-trace lemma, cycle-type classifier, calibration | 13/21 pure types excluded; twisted none (entry 2) |
| `flat/` | F₂-linear support of dim k, any amplitudes | k ≤ 9 excluded (k=9 by search); k=10 open (entry 3) |
| `lp2/` | real-state Y-parity LP; derived ((7,K,4))₄, ((6,K,3))₄ LPs | all feasible (entry 3) |
| `mixed/` | mixed ℤ₄ / two-qubit Weyl stabilizer halving argument checks | all mixtures excluded, unreviewed (entry 3) |

Rerun commands are in the journal entries. `bulk/`, `*.pkl`, logs are gitignored.
