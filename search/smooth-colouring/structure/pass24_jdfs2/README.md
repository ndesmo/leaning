# pass24_jdfs2: a second, independent exact solver for (J_α), cross-checked against jdfs

Status: written 2026-11-29 by a pass-24 subagent. **Not reviewed.** Labels: [own argument,
unreviewed], [numerical: …]. Nothing here is proved.

**Result in one line: 0 disagreements with jdfs on every task compared (n = 30, 105, 195), 0 SAT at
n = 195; the n = 195 cross-check is partial (see §5 for the numbers at hand-off), and the runs are
still going detached.**

## 1. What the program does

`jdfs2.rs` (Rust, rustc 1.85, single file, no dependencies). It was written from
`../pass20_descent/README.md` §3 and `../pass21_jalpha/README.md` §2 only. I did **not** read
`../pass22_jdfs/jdfs.rs`, `jsat.py` or `jcnf.py`; I read only jdfs's README (CLI, ck.txt format) and its
checkpoints.

- **Group and coordinates.** G = Z_X × Z_Y × Z_R with X = p^a, Y = q^b. It is stored as
  coordinate triples (x, y, k), with addition done coordinatewise. It is **not** CRT-cyclic as in jdfs.
  B♭ = [0,P1) × [0,Q1) × {0}, where P1 = p^{a−1} and Q1 = q^{b−1}.
- **Constraint, two necessary tests applied to every partial assignment:**
  1. **Tiling form (L1):** the boxes a + B♭, for a ∈ A = ψ(T), are pairwise disjoint. This is kept
     as a counter array `blocked[g]` = #{placed a with g − a ∈ B♭ − B♭, same fibre}. Disjointness
     implies injectivity, so there is no separate injectivity test.
  2. **Explicit shapes (pass21 §2):** every Z_R-fibre is contained in a C-shape (all y in one class
     mod Q1, and on each row y all x in one class mod P1) or a D-shape (the symmetric condition).
     This is kept as per-fibre "forced class" fields plus alive flags, with an undo trail.
- **Search.**
  - The **fixed** prime order is 2, 3, 5, 7, 11, …; there is no MRV. `--order l1,l2,…` gives any
    other fixed order, with 2 and 3 always first because they carry the task split.
  - When prime ℓ_i gets value h, every m ∈ T whose last prime in the order is ℓ_i is placed at
    e·h + ψ(s), where m = ℓ_i^e·s.
  - **Forward check:** every later prime keeps an explicit candidate list. At each node the list is
    filtered by "e·h + ψ(s) passes both tests". This is done for every m = ℓ^e·s ∈ T whose cofactor s
    is already known, with all exponents e (jdfs uses e = 1 only).
  - A node is dead when some list is empty.
- **Large primes** ℓ > n/2 are eliminated. A SAT leaf is completed by filling each fibre to a full
  C- or D-shape and giving the free slots to the large primes. The completed witness is then
  self-checked: the n boxes must tile G exactly. `--count` makes every prime a variable and counts
  leaves.
- **Task split, re-derived.** Aut(G) is the product of the unit groups acting coordinatewise. Per
  coordinate:
  - ψ2 reps are 0 or P^v;
  - ψ3 reps are the minima of the orbits of Stab(ψ2) on that coordinate;
  - weight = |orbit(ψ2)| · |Stab-orbit(ψ3)|.
  - The ids are my own. `compare.py` matches tasks by the canonical form of the pair (ψ2, ψ3)
    under Aut(G), computed again in Python from scratch.

### Why it is exact [own argument, unreviewed]

- Both tests are necessary conditions for a partial assignment to extend to a solution:
  - (1) because a solution satisfies A ⊕ B♭ = G (L1);
  - (2) because every fibre of a solution is a C- or D-shape (pass21 §2).
- At a complete assignment of the small primes, test (2) gives the completion argument of pass21 §2.
  Each consistent fibre lies in a shape with pq slots, so there are n slots in total and exactly
  #large free slots.
- With `--count` (no elimination), a complete assignment has n disjoint boxes of size |G|/n, so
  A ⊕ B♭ = G, which is (J_α) by L1.
- Forward checking only removes values that fail a necessary condition. The order of primes does not
  affect exactness.
- Every count in §3 equals brute force, so the code does not prune solutions on those instances
  [numerical].

## 2. Build and run

```
rustc -O -C target-cpu=native jdfs2.rs -o jdfs2.exe
jdfs2.exe N P A Q B R [--split 0|2] [--count] [--threads T] [--tlimit S] [--ckpt F] [--witdir D]
          [--keys F] [--first] [--listtasks] [--order l1,l2,...]
```

- The arguments are as for jsat/jdfs: R is the prime with α_R = 1, and R = 1 gives the two-prime
  cases.
- `--keys F` restricts the run to tasks whose (ψ2, ψ3) orbit occurs in F (lines `x,y,k x,y,k`).
- ck.txt lines are `task <id> <ψ2> <ψ3> done SAT|UNSAT nodes N time T weight W`. A `notdone TIMEOUT`
  line is not a checkpoint, so the task is retried on resume.
- `jdfs2b.exe` is the same source, built a second time after `--order` was added. The first exe was
  in use by a running job and could not be overwritten. The default behaviour of the two is
  identical.

Scripts:
- `val_counts.sh` and `val_counts_rev.sh`: count validation.
- `compare.py MINE JDFS N P A Q B R [--tasks]`: task-by-task agree / DISAGREE / undecided.
- `checkwits.sh [X]`: check_j on every witness.
- `run195.sh [T]`: the hard tasks first, then full sweeps.
- `run195_order.sh [T]`: the alternative order on the jdfs-TIMEOUT tasks.
- `summary.sh`: n = 195 progress and comparison.

## 3. Validation [numerical: jdfs2 vs brute_j.py / jdfs / check_j.py]

1. **Exact counts** (`logs/val_counts.log`): 22 of 22 instances match, both with split 0 (no
   symmetry) and as the weighted sum over jdfs2's own split-2 tasks.
   - The instances are the 20 two-prime instances of `../pass22_jdfs/val_counts.sh`, plus the
     three-prime n = 30 values 105216 (1,1,1) and 183168 (2,1,1) from brute_j.
   - Brute force produced 21 of the 22 expected values. The value for n = 21, α = (1,2) (9792) was
     produced by jsat and jdfs only.
   - **With the fully reversed order** (`--order` = all primes decreasing; `logs/val_counts_rev.log` (in `outputs.tar.gz`)),
     the 20 two-prime instances also all match.
   - **With order 2,3,13,11,7,5,…** (`logs/val_counts_order13.log` (in `outputs.tar.gz`)), both n = 30 three-prime counts
     match.
2. **Task split.** At n = 195, for all four α:
   - the orbit sets agree exactly with jdfs's ck.txt: 29415 / 47685 / 23443 / 36445 tasks, 0 keys
     only in one of them, 0 weight mismatches;
   - weights sum to |G|² (77000625, 213890625, 57836025 and 160655625).
3. **Task by task against jdfs** (`logs/cmp_v30.log`, `logs/cmp_f105.log`, `logs/cmp_o30.log`):
   - n = 30, all five α: 10834 tasks, 0 disagreements, 322 SAT.
   - n = 105 full runs, four α: 66020 tasks, 0 disagreements, 4 × 117 SAT.
   - n = 30 with order 13,11,7,5: 10834 tasks, 0 disagreements.
4. **Witnesses** (`logs/witness_checks.log`): all **790** SAT witnesses (n = 30 and 105) pass
   `python ../pass21_jalpha/check_j.py <wit> 5000`. That is 790 PASS and 0 FAIL.
5. **Negative control α = (1,1,1) at n = 195** (`logs/neg195_111.log` (in `outputs.tar.gz`)): 525 of 525 tasks UNSAT, in
   13 s with 8 threads, and agreeing with jdfs on all 525.

**How independent is the search tree?** [numerical]
- With the default increasing order, jdfs2's node count equals jdfs's, or exceeds it by exactly 1,
  on **every one** of the 65552 UNSAT tasks of the n = 105 full runs. The SAT tasks differ, because
  the value order differs and the search stops at the first solution. At n = 195, task 153 of (3,2,1)
  took 108826 nodes against jdfs's 108825.
- So jdfs's MRV almost always picks the smallest remaining prime, and the two programs' pruning is
  essentially equivalent. The code and encoding are independent, but the default search tree is
  nearly the same as jdfs's.
- That near-identity is itself a strong consistency check of the two implementations. It is still
  not a different search.
- For a **genuinely different tree**, `--order 13,11,7,5` (2, 3, 13, 11, 7, 5, 17, …) gives about
  10× more nodes at n = 30, with the same answers. That order is being run on the 67 jdfs-TIMEOUT
  tasks at n = 195 (§5).

## 4. Differences from jdfs (as far as its README says)

| | jdfs | jdfs2 |
|---|---|---|
| group | CRT-cyclic Z_N, bitset rotations | coordinates (x, y, k) |
| constraint | residue counters (C/D consistency) + injectivity | box-disjointness (tiling form) + explicit C/D shape classes |
| domains | bitset intersection, e = 1 occurrences | explicit candidate lists, all exponents e |
| branching | MRV on primes | fixed order (default increasing; `--order` for any other) |
| task ids | jsat's orbit code | own orbit code; matched by canonical orbit key |

There is no shared code with jdfs, jsat or jcnf.

## 5. n = 195 results

- `run195.sh 8` (default order) first runs, for each α, the jdfs-TIMEOUT keys plus the top 300 jdfs
  tasks by nodes (`out/hard_<α>.txt`, 300 keys each), and then the full sweep.
- `run195_order.sh 2` runs the alternative order on the 67 TIMEOUT keys (`out/timeout_<α>.txt`).
  That is 15 / 30 / 11 / 11 keys for (3,2,1) / (2,3,1) / (2,1,2) / (1,2,2). I counted the unique
  (ψ2, ψ3) pairs with any TIMEOUT line in jdfs ck.txt; other notes say "51", and I did not reconcile
  the two numbers.
- Checkpoints are in `out/n195_<α>/ck.txt` and `out/o195_<α>/ck.txt`. Run `./summary.sh` for the
  current state.

Snapshot at hand-off: see the block appended below by the subagent at the end of its budget.

The machine was at 96–100% load from other jobs throughout. jdfs2 ran at about 200–400 nodes/s per
thread under that load, against about 5000 nodes/s per thread when the load was lower.

## 6. Resume (PIDs in `logs/pids.txt`)

From this directory (Git Bash):
```
./run195.sh 8          # resumes from out/n195_*/ck.txt (skips done tasks)
./run195_order.sh 2    # resumes from out/o195_*/ck.txt
./summary.sh
./checkwits.sh 5000    # if any wit_task_*.txt appears under out/n195_* or out/o195_*
```
Or detached from PowerShell:
`Start-Process "C:\Program Files\Git\usr\bin\sh.exe" -ArgumentList "<dir>/run195.sh 8" -WorkingDirectory <dir> -WindowStyle Hidden`.

Do not run two processes on the same ck.txt.

## 7. Verdict

- **Independence.**
  - Code: written from the definitions, with no shared code.
  - Encoding: tiling-form box disjointness plus explicit shapes, on coordinates rather than CRT.
  - Task split: re-derived, and the orbit sets and weights agree with jdfs.
  - **Caveat:** in the default order the search tree is nearly identical to jdfs's (node counts
    within 1 on almost all tasks). Only the `--order 13,11,7,5` runs explore a different tree.
- **Agreement.** There are 0 disagreements with jdfs on every task compared: 10834 at n = 30,
  66020 at n = 105, 525 for the (1,1,1) control at 195, and the n = 195 tasks decided so far (§5).
- **No SAT at n = 195.**
- **Not decided by jdfs2 alone:** no α at n = 195 is complete in jdfs2 at hand-off.
  - A complete jdfs2 sweep in which every task agrees would make "(J_α) UNSAT for these four α"
    [numerical: two independent programs].
  - It would still not be proved.

### Snapshot at hand-off (2026-11-29 08:06)

The `o195 alpha=212` run had not finished any task at hand-off ("0 done" means no task
completed yet, not an empty sweep). This snapshot is of uncommitted outputs and is not checkable
from the repo.

```
== n195 alpha=321 (3 3 5 2 13): 300 done, 0 SAT, 0 TIMEOUT lines
mine status: {'UNSAT': 300}
agree 300  DISAGREE 0  undecided 0
== n195 alpha=231 (3 2 5 3 13): 96 done, 0 SAT, 0 TIMEOUT lines
mine status: {'UNSAT': 96}
agree 96  DISAGREE 0  undecided 0
== o195 alpha=212 (3 2 13 2 5): 0 done, 0 SAT, 0 TIMEOUT lines
mine status: {}
agree 0  DISAGREE 0  undecided 0
```

Running at hand-off: run195.sh (driver PID 34764, jdfs2.exe PID 19868, 8 threads) and run195_order.sh (driver PID 6736, 2 threads).
Estimated remaining work for the full sweeps under the current load: hours (about 12M jdfs nodes in total over the four alpha, at roughly 2-3k nodes/s aggregate). This is an extrapolation and was not measured.
