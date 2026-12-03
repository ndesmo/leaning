# pass23_jcheck: an independent CNF checker for the (J_α) task problems

Status: written 2026-11-29 by a pass-23 subagent. **Not reviewed.** Label: **[numerical: independent
checker, unreviewed]**. Nothing here is proved. **Result in one line: 0 disagreements with jdfs so
far, but the cross-check at n = 195 is small and only covers easy tasks, and no jdfs-TIMEOUT task has
been decided yet.**

## 1. What was built

`jcnf.py` is a CNF encoding solved with CaDiCaL 1.9.5 (`pysat`, solver `cadical195`). It shares no
code with `../pass21_jalpha/jsat.py` or `../pass22_jdfs/jdfs.rs`, and it uses a different
formulation.

- **What it encodes.** It works from the definition (`../pass20_descent/README.md` §3) in its
  tiling form (lemma L1 there):
  - G = Z_{p^ea} × Z_{q^eb} × Z_r and B♭ = [0,p^{ea−1}) × [0,q^{eb−1}) × {0};
  - ψ (its values on the primes ≤ n) is a solution iff ψ({1..n}) consists of n distinct points A
    with A ⊕ B♭ = G.
- **What it does not use.** The C/D fibre rule of pass21 §2 is **not** used. jsat and jdfs both
  encode that rule. So agreement also tests the pass-21 §2 equivalence argument.
- **Clauses:**
  - one-hot ψ_c(ℓ) per prime and coordinate;
  - composites through t = t′·ℓ addition tables, each coordinate separately;
  - u_g ("g ∈ A") with ψ(t) = g → u_g;
  - exact cover of every cell by translates u_g + B♭: one at-least-one clause per cell, plus
    binary clauses on differences in (B♭ − B♭) \ {0};
  - injectivity on coprime pairs, which is enough because ψ is a homomorphism.
- **Large primes.** Primes ℓ with 2ℓ > n are free points. The exact cover gives |A| = n and
  injectivity gives |ψ(small)| = #small, so the large primes exactly fill the leftover points of A.
  `--alllarge` (implied by `count`) makes every prime a variable.
- **Tasks.** Tasks are read as (id, ψ(2), ψ(3)) straight from jdfs `ck.txt` (read-only) and solved
  under assumptions on one incremental solver per α. The orbit/task code is not re-implemented.
  Values are in witness coordinates.
- **Time limit.** The per-task limit is wall-clock, checked between conflict-budget chunks of
  20000. A task over the limit is recorded `UNKNOWN`, and a resume retries it.
- **SAT tasks.** A SAT task writes `wit_<n>_<p ea q eb r>_task_<id>.txt` in check_j format. The
  values are recomputed from the prime values, not read off the CNF.

Helper scripts:
- `tasks_from_ck.py`: makes task lists from a ck.txt (random sample / hardest by jdfs nodes /
  TIMEOUT).
- `compare.py`: compares verdicts per task.
- `checkwits.sh`: runs check_j.py on the witnesses.
- `val_counts.sh`: the count validation.
- `summary.sh`: the current state.

## 2. Validation

1. **Counts** (`logs/val_counts.log` (in `outputs.tar.gz`)). `jcnf.py … count` (model enumeration over all prime values,
   no symmetry) matches **all 20** two-prime instances of the pass-21 brute-force table:
   - n = 6, 10, 14, 15, 21, including n = 21 (1,2) = 9792 and (2,1) = 13248.
   - I started the three-prime n = 30 counts (105216, 183168) but killed them unfinished to free
     CPU. **They are not compared.**
2. **n = 30, every split-2 task of all five configurations** (`logs/cmp_v30.log` (in `outputs.tar.gz`)):
   - (1,1,1), (2,3,1), (2,1,2), (3,2,1), (1,2,2) in jdfs' `v30_*` naming;
   - 10834 tasks, **0 disagreements with jdfs** (which itself agrees with jsat on these);
   - this covers all **322 SAT tasks**. All 322 jcnf witnesses pass `../pass21_jalpha/check_j.py`
     with X = 1000 (`logs/witcheck_v30.log` (in `cited.tar.gz`), `out/v30w.tar.gz`, which must be unpacked to give `out/v30w/`).
3. **n = 105 positive control.**
   - (2,1,2) (`105 3 2 7 2 5`), task 1356, came out SAT in 69 s. The witness
     `out/c105/wit_105_32725_task_1356.txt` (in `cited.tar.gz`) passes check_j with X = 2000 (`logs/witcheck_c105.log` (in `cited.tar.gz`)).
   - Task 7409 also came out SAT (55 s) and its witness passes check_j too. Task 7464 was still running at hand-off.
   - **Weakness:** on the hardest n = 105 SAT tasks (1093, 38, 832, the first SAT ids in the
     pass-22 table), jcnf reached UNKNOWN after about 400 s on the starved machine. Also, the 70
     n = 105 jdfs-UNSAT tasks that finished agree with jdfs (`out/c105/res_*.txt` (in `outputs.tar.gz`)), and 0
     disagree.
4. **Negative control.** n = 30 (1,1,1), the multiplicative case, gives all 140 tasks UNSAT,
   matching jdfs. The n = 195 (1,1,1) control was not run.

## 3. n = 195 cross-check of jdfs UNSAT tasks (snapshot at hand-off)

The sample per α was 80 + 150 random UNSAT tasks (seeds 23 and 24) and the 20 jdfs-hardest
(`out/n195/allunsat_<α>.txt`). The run order put the random tasks first.

| α | compared | agree | disagree | jcnf UNKNOWN |
|---|---|---|---|---|
| (3,2,1) | 10 | 9 | 0 | 1 (task 2181, > 139 s) |
| (2,3,1) | 12 | 12 | 0 | 0 |
| (2,1,2) | 114 | 114 | 0 | 0 |
| (1,2,2) | 116 | 116 | 0 | 0 |

- **Total 251 agree, 0 disagree.** This is below the requested 300. The runs were still going at
  hand-off.
- **Honest caveat:** every task jcnf has decided so far has jdfs nodes = 0, i.e. jdfs refuted it at
  the root. Those are 86–96% of all jdfs UNSAT tasks.
  - On the first harder tasks (jdfs nodes ≥ 5000), jcnf did not finish within 60–600 s of
    starved wall time.
  - So the cross-check so far tests the root-level logic (injectivity, fibre consistency, prime
    domains) and the task values. It does not yet test jdfs's search on hard tasks.

## 4. jdfs-TIMEOUT tasks at n = 195

The lists come from the four ck.txt files at about 13:00 (`out/n195/timeout_<α>.txt`, 41 tasks):

| α | TIMEOUT tasks |
|---|---|
| (3,2,1) | 12 |
| (2,3,1) | 13 |
| (2,1,2) | 10 |
| (1,2,2) | 6 |

- For (2,1,2) and (1,2,2), every other task in ck.txt is done UNSAT. So these 10 and 6 tasks are
  all that stands between jdfs and a complete UNSAT for those α.
- jcnf runs on the (2,1,2) and (1,2,2) TIMEOUT lists were started with `--tlimit 1500` (wall). At
  hand-off **none had been decided** (the first task of each was still running after more than
  20 min). (3,2,1) and (2,3,1) TIMEOUT tasks were not started, for lack of threads.
- **No SAT witness was found anywhere at n = 195.**

## 5. Machine note

During this pass every process got about 10–15% of a core: about 1.5 cores in total across about
12 processes, although Windows reported low load. All wall times are therefore about 7–10× the
CPU time. jcnf's CNFs are large:
- 3.0M clauses for (3,2,1);
- 8.0M for (2,3,1);
- 7.6M for (2,1,2);
- 9.7M for (1,2,2).

Building one takes 40–190 s on this machine.

## 6. Reproduction (Git Bash, from this directory)

```
./val_counts.sh > logs/val_counts.log
J=../pass22_jdfs/out
for x in "21315 2 1 3 1 5" "22335 2 2 3 3 5" "22523 2 2 5 2 3" "23325 2 3 3 2 5" "32522 3 2 5 2 2"; do set -- $x
  python tasks_from_ck.py $J/v30_$1/ck.txt out/v30/tasks_$1.txt
  python jcnf.py 30 $2 $3 $4 $5 $6 tasks out/v30/tasks_$1.txt out/v30/res_$1.txt --witdir out/v30w
  python compare.py out/v30/tasks_$1.txt out/v30/res_$1.txt; done
X=1000 ./checkwits.sh out/v30w
# n = 105 positive control
python jcnf.py 105 3 2 7 2 5 tasks out/c105/pos_32725.txt out/c105/res_pos_32725.txt --witdir out/c105 --tlimit 600
python ../pass21_jalpha/check_j.py out/c105/wit_105_32725_task_1356.txt 2000
# n = 195 (resumable: decided tasks in the result file are skipped)
python tasks_from_ck.py $J/n195_212/ck.txt out/n195/timeout_212.txt --select timeout
python jcnf.py 195 3 2 13 2 5 tasks out/n195/timeout_212.txt out/n195/res_timeout_212.txt --witdir out/n195 --tlimit 1500
python jcnf.py 195 5 2 13 2 3 tasks out/n195/timeout_122.txt out/n195/res_timeout_122.txt --witdir out/n195 --tlimit 1500
python jcnf.py 195 3 3 5 2 13 tasks out/n195/unsat2_321.txt out/n195/res_unsat_321.txt --witdir out/n195 --tlimit 60
python jcnf.py 195 3 2 5 3 13 tasks out/n195/unsat2_231.txt out/n195/res_unsat_231.txt --witdir out/n195 --tlimit 60
python jcnf.py 195 3 2 13 2 5 tasks out/n195/unsat2_212.txt out/n195/res_unsat_212.txt --witdir out/n195 --tlimit 60
python jcnf.py 195 5 2 13 2 3 tasks out/n195/unsat2_122.txt out/n195/res_unsat_122.txt --witdir out/n195 --tlimit 60
./summary.sh                      # current state; flags any SAT witness in out/n195
```

Any `wit_*` in `out/n195/` (in `outputs.tar.gz`) **must** be checked with `python ../pass21_jalpha/check_j.py <wit> 5000`.
Runs started before the naming change may write `wit_task_<id>.txt`.

## 7. Verdict

- jcnf is an independent formulation: exact cover by B♭ translates, with no C/D fibre theory.
- It is validated [numerical]:
  - 20/20 brute-force counts;
  - 10834/10834 n = 30 tasks agree with jdfs, including 322 SAT tasks whose witnesses all pass
    check_j;
  - one n = 105 SAT witness passes check_j.
- At n = 195 it agrees with jdfs on all 251 tasks it decided, with **0 disagreements**. But those
  are root-trivial tasks.
- It has **not** decided any hard task or any jdfs-TIMEOUT task.
- On this machine, plain CDCL on the tiling CNF is too slow to serve as the second program on the
  hard tasks. It certifies the easy majority only.
- **No α at n = 195 is decided by this pass.**
