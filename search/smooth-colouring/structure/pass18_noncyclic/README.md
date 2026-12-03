# pass18_noncyclic: mixed m_π = 15 with non-cyclic H (Z3²×Z25, Z9×Z5², Z3²×Z5²)

Status: written 2026-11-28 by a pass-18 subagent. Not reviewed. `SPEC.md` has the finite system and
its proofs [own argument, unreviewed].

**Summary in one line.** Theorem 4 and Σ_R do not apply to non-cyclic H. The correct system is
the general Σ_H, with B' free. Its SAT encoding passes count and witness controls, but it is
**too weak to decide n = 195** within the budget. At n = 195 only trivial tasks closed. **There
is no result for any non-cyclic H.**

## Files

- `ncsat.py`: the SAT encoding of Σ_H, solved with pysat (glucose4 by default). It uses Aut(G)
  orbit splitting on (ψ(2), ψ(3)) and writes one checkpoint per task: `task_<id>.txt` for
  SAT/UNSAT, or `task_<id>.unk` when the conflict budget ran out. Finished `.txt` tasks are skipped
  on resume, and `.unk` tasks are redone. Options:
  - `--aper`: B' aperiodic;
  - `--budget N`: a conflict budget per task;
  - `--count`: projected count over prime values;
  - `--fix2` / `--fix3`;
  - control-only options `--fixB WIT [--fixpsi [--fixpsimax L]]`;
  - unused implied constraints `--ocard`, `--cover`, `--card`.
- `brute_nc.py`: a naive independent counter. It enumerates every ψ, then runs a direct search for
  B with ψ([n]) + B = G. It shares no code with ncsat.py.
- `check_nc.py`: a witness checker written from the definition. It checks:
  - the tiling, by counting all sums;
  - that χ(a), …, χ(na) are distinct for every a ≤ X, where χ(x) is the m with
    ψ(x) − ψ(m) ∈ B. Primes > n get pseudo-random ψ values.
- `lift.py`: lifts a case-(a) witness on Z3×Z5×Zr to H = G3×G5 using the Theorem-1 embeddings.
- `wit/`: witnesses, plus `bad_w30.txt`, a perturbed witness that the checker must reject (packed in
  `cited.tar.gz`, see SUMMARY.md).
- `logs/`: logs. `out/`: checkpoints.

## Controls

**Count controls.** brute_nc.py and `ncsat.py --split 0 --count` agree in every case
(`logs/count_controls.log` (in `outputs.tar.gz`)).

| n | G | fixed | count |
|---|---|---|---|
| 6 | Z2²×Z3 | none | 186 |
| 6 | Z4×Z3 | none | 98 |
| 10 | Z2²×Z5 | none | 876 |
| 10 | Z4×Z5 | none | 348 |
| 10 | Z2²×Z5 | ψ(2) = (1,0,1), (0,1,1), (1,1,2), one Aut orbit | 59 each |
| 12 | Z4²×Z3 | (1,0,1), (0,1,0) | 256 |
| 12 | Z4²×Z3 | (1,0,1), (1,1,2) | 576 |
| 12 | Z2²×Z4×Z3 | (0,0,1,1), (1,0,1,0) | 480 |
| 12 | Z2²×Z4×Z3 | (0,1,1,2), (1,1,3,1) | 1078 |
| 12 | several | ψ(2) or ψ(3) of order too small | 0 |

Two n = 15 (Z3²×Z5) brute runs were still going when the pass ended. If they finished, their
lines are at the end of the log.

**Positive controls, with non-cyclic H and aperiodic B'.**
- `ncsat.py 30 --G <G> --split 1 --aper --first` is SAT in under 0.3 s for G = Z2²×Z9×Z5, Z4×Z3²×Z5
  and Z2²×Z3²×Z5.
- All three witnesses (`wit/w30_*_aper.txt` (in `cited.tar.gz`)) pass `check_nc.py` with X = 3000. They have aperiodic
  B', 5 fibres of 6, and the colouring holds for a ≤ 3000.
- `wit/bad_w30.txt` (in `cited.tar.gz`) is REJECTED.

**n = 105 (Z7 for K).**
- A case-(a) witness was found on Z3×Z5×Z7 (0.5 s) and lifted with `lift.py` to all four H.
- All five witnesses pass `check_nc.py` with X = 3000.
- The encoding accepts the lifted Z3²×Z25 witness when it is fixed in full (`--fixB --fixpsi`, SAT
  instantly). It also re-finds a solution with B' and primes ≤ 13 fixed.

**Negative finding about the encoding.** With only B' and (ψ(2), ψ(3)) fixed at n = 105, or with
only (ψ(2), ψ(3)) fixed, glucose4 did **not** find the known solution in 200–300 s. This held for
every variant tried (plain, `--ocard`, `--cover`, `--cover --card`; `logs/ctl105_var_*.log` (in `outputs.tar.gz`)).
- With B' free, the search over the 44 primes propagates poorly.
- So the search is complete in principle, but weak in practice. Any NONE from it would be
  trustworthy, but it does not reach them.

## n = 195

```
# from this directory; resumable (task_<id>.txt skipped, .unk redone)
python ncsat.py 195 --G 3,3,5,5,13 --split 2 --aper --procs 5 --budget 100000 --outdir out/n195_3x3_5x5 > logs/n195_3x3_5x5_runN.log 2>&1
python ncsat.py 195 --G 9,5,5,13  --split 2 --aper --procs 5 --budget 100000 --outdir out/n195_9_5x5      # not started
python ncsat.py 195 --G 3,3,25,13 --split 2 --aper --procs 5 --budget 100000 --outdir out/n195_3x3_25     # not started
ls out/n195_3x3_5x5/task_*.txt | wc -l ; ls out/n195_3x3_5x5/*.unk | wc -l ; grep -l ^SAT out/n195_3x3_5x5/task_*.txt
```

**H = Z3²×Z5² (720 tasks, `--aper`, budget 10⁵ conflicts).** About 20 minutes into run 1:
- 44 tasks were UNSAT. All of them are trivial, at under 0.03 s each.
- 31 tasks were UNKNOWN, at about 30 s each.
- No task was SAT.

The run was left going detached with 5 processes, and later passes can resume it. It is
**partial**, and on this evidence most non-trivial tasks will be UNKNOWN at this budget.

H = Z9×Z5² and Z3²×Z25 were not run.

## Verdict

There is no exclusion and no witness for any non-cyclic H. The deliverables are:
- the correct finite system (SPEC.md), which also covers cyclic H without Theorem 4;
- a validated but weak encoding.

Next options:
1. Strengthen propagation: enumerate the size-15 tiles B' of each H up to Aut(H) and translation,
   then solve one fixed-B' instance each. Fixed B' plus fixed small primes solves instantly, so
   the cost is in the number of B' classes.
2. A dedicated DFS in the style of rsearch, with B' grown jointly.
3. Derive structure for these non-good groups, for example through the Z3²/Z5² quotients, to get
   shape families like Σ_R.
