# pass22_jdfs: a direct DFS solver for (J_α), validated, with n = 195 runs in progress

Status: written 2026-11-29 by a pass-22 subagent. **Not reviewed.** Labels: [numerical: jdfs],
[numerical: cross-check against jsat.py / brute_j.py / check_j.py]. Nothing here is proved.

**Result in one line: the solver is validated and much faster than jsat.py, but no α at n = 195 is
decided yet.** Every finished n = 195 task is UNSAT, and no SAT task has been found. The runs are
still going and can be resumed (§5).

## 1. What was built

`jdfs.rs` is a Rust program (rustc 1.85.1) for the problem of `../pass21_jalpha/README.md` §2. It
uses the same constraint set as `jsat.py`:
- (R1) ψ is injective on T = {m ≤ n : no prime factor > n/2};
- (R2′) every Z_r-fibre is C-consistent or D-consistent.

The large primes are completed into the free slots, with the same construction as `Enc.complete`.
The solver does not use SAT or CNF. Implementation:

- **Group.** G = Z_{p^a} × Z_{q^b} × Z_r is treated as cyclic Z_N with N = p^a q^b r, via CRT.
  Translating a set is then a rotation of a bitset.
- **Fibre state.** For each fibre the solver keeps exact counters, so adding or removing a point is
  O(1) and the two are exact inverses:
  - y-residues mod q^{b−1}, and for each row y the x-residues mod p^{a−1} (the C side);
  - the symmetric counters for the D side.
  A fibre is alive while it is C-consistent or D-consistent.
- **Propagation at each node.**
  - Allowed = {g unused : adding g keeps its fibre C- or D-consistent}.
  - For each unassigned prime ℓ: dom(ℓ) = ⋂ (Allowed − ψ(s)), over the elements m = ℓ·s ∈ T in
    which ℓ occurs exactly once and every prime of s is already assigned. If any dom(ℓ) is empty,
    the solver backtracks.
- **Branching.** It branches on the prime with the smallest domain (MRV). For each value it places
  every element completed by that assignment, with an exact incremental injectivity and fibre
  test for all exponents, then recurses.
- **Exact counts.** All pruning uses necessary conditions only, and there is no symmetry breaking
  inside a task. So `--count` counts exactly.
- **Tasks.** The task split is the same as jsat.py `--split 0/1/2`: the same orbit code, the same
  ids, values and weights. Each task fixes ψ(2) and ψ(3). The task counts at 195 are 29415, 47685,
  23443 and 36445, plus 525 for α = (1,1,1), and the weights sum to |G|². Both agree with pass 21.
- **Checkpoint.** The checkpoint file has one line per finished task:
  `task <id> <ψ2> <ψ3> done SAT|UNSAT nodes .. time .. weight ..`.
  - A task that hits the per-task wall limit `--tlimit` writes a `notdone TIMEOUT` line instead.
    That line is not a checkpoint, so the task is retried on resume.
  - A SAT task writes `wit_task_<id>.txt` in jsat/check_j format.

Other files:
- `val_counts.sh`: count validation.
- `jsat_v30.sh`: jsat reference runs at n = 30.
- `cmp_jsat.py`: per-task comparison with jsat checkpoint dirs.
- `checkall.sh`: runs check_j on every validation witness.
- `run195.ps1`: launcher for the n = 195 runs.
- `jdsum.sh`: n = 195 progress summary.

## 2. Build and run

```
rustc -O -C target-cpu=native jdfs.rs -o jdfs.exe        # (the .exe/.pdb are not committed)
jdfs.exe N P EA Q EB R [--split 0|1|2] [--threads T] [--tlimit SEC] [--ckpt FILE] [--witdir DIR]
         [--alllarge] [--count] [--first] [--only i,j] [--range A B]
```

Arguments are as for jsat.py: R is the prime with α_R = 1, and R = 1 gives the two-prime cases.

## 3. Validation (all done before the n = 195 runs, logs in `logs/`)

1. **Counts against brute force** [numerical: jdfs `--alllarge --count` vs brute_j.py and
   jsat.py]. See `logs/val_counts.log`.
   - All 20 count instances of the pass-21 table match exactly: n = 6, 10, 14, 15, 21 with various
     α. This includes n = 21, α = (1,2) = 9792, which only jsat had computed.
   - They match both without symmetry (split 0) and as a weighted sum over the split-2 tasks.
   - Three-prime counts at n = 30 against a new brute_j.py run:
     - α = (1,1,1): 105216 = 105216 (`logs/brute30_111.log` (in `outputs.tar.gz`));
     - α = (2,1,1): 183168 = 183168 (`logs/brute30_211.log` (in `outputs.tar.gz`));
     - a third brute run (5:2) did not finish within its 40-minute timeout, so it is not compared.
2. **SAT/UNSAT per task against jsat.py, with large-prime elimination** (`cmp_jsat.py`, see
   `logs/cmp_jsat_pertask.log` (in `outputs.tar.gz`) and `logs/cmp_jsat_n195.log` (in `outputs.tar.gz`)). There are 0 disagreements in every
   comparison below:
   - n = 30: every split-2 task of (3,2,1), (2,3,1), (2,1,2), (1,2,2) and (1,1,1). That is
     2618 + 3710 + 1850 + 2516 + 140 = 10834 tasks, and jsat was run fresh by `jsat_v30.sh`.
   - n = 105: every task jsat had finished in pass 21. That is 46 + 1094 + 833 tasks for (2,3,1),
     (2,1,2) and (1,2,2).
   - n = 195: every task jsat finished in pass 21, all UNSAT in both programs:
     - (3,2,1): 124;
     - (2,3,1): 103;
     - (2,1,2): 3627;
     - (1,2,2): 2674;
     - (1,1,1): 23.
3. **Positive controls.** All 8 controls of the pass-21 table come out SAT. The first SAT task
   ids at n = 105 are the same as jsat's: 46 for (2,3,1), 1093 for (2,1,2) and 833 for (1,2,2).
   - Every control witness passes `../pass21_jalpha/check_j.py` with X = 5000: max |Â| ≤ 2.2e-14,
     plus (I), (T) and (C). See `logs/witness_checks_controls.log`.
   - In addition, all SAT witnesses of the full n = 30 and n = 105 runs (790 in total) are being
     checked with X = 2000 (`logs/witness_checks_all.log`). At the time of writing 561 had been
     checked, all PASS, 0 FAIL. The check loop runs
     in a background shell and may not survive the hand-off. Rerun `./checkall.sh` to finish it.
4. **Negative control α = (1,1,1) at n = 195** (the multiplicative case, known NONE): **all 525
   tasks finished UNSAT in 1.3 s** with 4 threads (`out/neg195_111/ck.txt`,
   `logs/neg195_111_run1.log` (in `outputs.tar.gz`)). jsat had finished only 23 of them, at 250–340 s each. This is the
   first complete run of that control [numerical: jdfs, single program].

Remark (not used): the full n = 105 split-2 runs have exactly 117 SAT tasks for each of the four α
(`logs/f105_*.log` (in `outputs.tar.gz`)).

## 4. n = 195 (split 2, `--tlimit 60`)

- **CPU.** The machine was fully loaded by other runs: 12-core rsat, the zpat2 runs, and others,
  with load at 100%. The jdfs processes got only about 15% of a core per thread, so all wall
  times below are pessimistic.
- **Snapshot** at the end of the pass-22 time budget, from `./jdsum.sh`:

| α | tasks | done (all UNSAT) | SAT | sum of task times |
|---|---|---|---|---|
| (3,2,1) | 29415 | 1842 (6.3%) | 0 | 196 s |
| (2,3,1) | 47685 | 6478 (13.6%) | 0 | 292 s |
| (2,1,2) | 23443 | 3838 (16.4%) | 0 | 177 s |
| (1,2,2) | 36445 | 2775 (7.6%) | 0 | 159 s |

Run `./jdsum.sh` for the current state. **No SAT task. No α decided** [numerical: jdfs, partial].

**Throughput against jsat.py** (pass 21: 23 min with 1 process per α, `JSAT_TLIMIT=20`):

| α | jsat done | jdfs done |
|---|---|---|
| (3,2,1) | 124 | 1842 |
| (2,3,1) | 103 | 6478 |

- jdfs reached those numbers in about 10 min of starved wall time.
- Most jdfs tasks take ≤ 0.1 s; the median is milliseconds.
- In pass 21, tasks in group ψ(2) = (0,0,1) needed more than 20 s under jsat. jdfs finishes them
  in 0.5–50 s; the slowest so far is task 144 of (3,2,1), with 23913 nodes.
- On the negative control the speed-up is more than 10⁴ per task.
- The node rate is about 10⁴ nodes/s per unloaded core.
- The cost is concentrated in a few hard tasks per ψ(2) group. Those can exceed the 60 s wall
  limit on the loaded machine; they are written as TIMEOUT and retried on resume.

## 5. Resume (PIDs at hand-off)

The processes are detached and run until their task lists end.

| α | PID | started by | threads |
|---|---|---|---|
| (3,2,1) | 37512 | `logs/pids_run2.txt` (in `outputs.tar.gz`) | 2 |
| (2,3,1) | 15024 | `logs/pids_run2.txt` (in `outputs.tar.gz`) | 2 |
| (2,1,2) | 8792 | `logs/pids_run1.txt` (in `outputs.tar.gz`) | 1 |
| (1,2,2) | 36584 | `logs/pids_run1.txt` (in `outputs.tar.gz`) | 1 |

Each run skips the tasks that are done in its `out/n195_<α>/ck.txt`. To resume after they stop or
are killed, run from this directory in PowerShell:

```
.\run195.ps1 -Threads 1 -TLimit 60 -Tag run3     # same 4 commands, resumes from out\n195_*\ck.txt
# or individually, e.g.
jdfs.exe 195 3 3 5 2 13 --split 2 --threads 2 --tlimit 60 --ckpt out\n195_321\ck.txt --witdir out\n195_321
jdfs.exe 195 3 2 5 3 13 --split 2 --threads 2 --tlimit 60 --ckpt out\n195_231\ck.txt --witdir out\n195_231
jdfs.exe 195 3 2 13 2 5 --split 2 --threads 1 --tlimit 60 --ckpt out\n195_212\ck.txt --witdir out\n195_212
jdfs.exe 195 5 2 13 2 3 --split 2 --threads 1 --tlimit 60 --ckpt out\n195_122\ck.txt --witdir out\n195_122
```

- Do not run two processes on the same ck.txt at once: they would duplicate work, though the
  results would still be correct.
- After the first sweep, rerun with `--tlimit 0` (no limit) or a large limit, to finish the
  TIMEOUT tasks.
- A SAT line produces `out/n195_<α>/wit_task_<id>.txt`. It **must** be checked with
  `python ../pass21_jalpha/check_j.py <wit> 5000`, and then reviewed, before anything is claimed.

Sizes:
- Checkpoints are about 100 bytes per task, so each `out/n195_*/ck.txt` stays under 5 MB.
- The jsat reference dirs `out/jsat30_*` (about 15 MB of small files) and the binaries are listed
  in `.gitignore`. They can be regenerated with `jsat_v30.sh` and the build command.

## 6. Verdict

- **Validated** [numerical]:
  - exact count agreement with brute force on 22 instances;
  - per-task SAT/UNSAT agreement with jsat on 19.6k tasks;
  - every witness checked so far passes the independent definition checker;
  - the (1,1,1) negative control is now complete and UNSAT.
- **Not decided:** none of the four target α at 195.
  - The runs are about 6–16% through.
  - All finished tasks are UNSAT, which is partial evidence only.
  - With a few unloaded cores, the remaining work looks like hours, not days. That is an
    extrapolation from the task-time distribution and is not measured.
- A complete UNSAT for an α would still be a single-program result. It would need a second
  independent program, or jsat on the hard tasks, before being called more than
  [numerical: jdfs].
