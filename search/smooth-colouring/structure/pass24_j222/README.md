# pass24_j222: the level α = (2,2,2) — structure of (J_{2,2,2}) and a search at n = 195

Status: written 2026-11-29 by a pass-24 subagent. **Not reviewed.** Labels: [own argument,
unreviewed], [numerical: script], [paper: …, not re-read this pass]. Nothing here is proved.

**In one paragraph.**
- (J_{2,2,2}) is exactly a tiling of the torus G = Z_9 × Z_25 × Z_169 by translates of the brick
  Q = [0,3) × [0,5) × [0,13), with the translates forming ψ(T) (§1).
- The C/D fibre reformulation of pass 21 does not extend (§2.1). There is an exact
  block hierarchy (§2.2), but its pieces are not forced to be unions of cosets (§2.3).
- Two reductions do hold (§2.4):
  - S_c: if every ψ(ℓ) has c-coordinate ≡ 0 mod p_c, the solution is a lift of (J_{(2,2,2)−e_c});
  - K_c: if A is K_c-periodic, then A lies in some S_a.
  General brick tilings escape both (an explicit tiling, §2.5). So there is no fibre-type
  structure theorem, and the search uses brick packing directly (§3).
- Empirically, every (J_{2,2,2}) solution found at n = 30 and n = 105 is a lift (§2.6).
- At n = 195 the new solver `j3dfs` has finished **86962 of 123913 tasks, all UNSAT, 0 SAT**
  (snapshot at hand-off, §4). Pass 25: the run finished, 123913/123913 UNSAT, 0 SAT — NONE by one program.

## 1. What (J_{2,2,2}) is [own argument, unreviewed; rests on pass20 L0/L1]

(J_α) is defined in `../pass20_descent/README.md` §3: ψ: Z^44 → Z_{M_α} and A = ψ(T) as a
multiset, with Â(χ) = 0 for every χ ≠ 1 whose components have order 1 or p^{α_p}.

For α = (2,2,2), M_α = 9·25·169 = 38025 and the seven conditions are Φ_s | A for
s ∈ {9, 25, 169, 225, 1521, 4225, 38025}. By pass20 L1 (with L_p = {1}, so B_p = [0, p)):

  **(J_{2,2,2}) ⇔ A ⊕ Q = G**, where Q = [0,3) × [0,5) × [0,13) (|Q| = 195, |A| = 195).

So A is the corner set of a tiling of the torus by 3×5×13 bricks. Injectivity follows from the
tiling. This is the form the solver uses.

## 2. Structure

### 2.1 Why the C/D fibre reformulation fails
Pass21 §2 step 1 needs α_r = 1, so that the allowed orders on Z_r are all characters and the fibres
over Z_r separate. With α_13 = 2 the characters of order 13 on Z_169 are unconstrained, so the fibres
A ∩ (· × · × {k}) do not decouple. Step 2 also needs only two variables: for a 0/1 function h(i, j),
"ĥ = 0 off the axes" means h = u(i) + v(j), which forces dependence on one variable. With three
variables the analogous condition is h = u(j,k) + v(i,k) + w(i,j), and that does **not** force
this (§2.3).

### 2.2 Exact block hierarchy [own argument, unreviewed; tested, T2]
Write each coordinate as x_p = ρ_p + p·i_p, with digit ρ_p ∈ [0, p) and high part i_p ∈ Z_p. For
∅ ≠ P ⊆ {3, 5, 13} and a digit tuple ρ_P, let N_{ρ_P} be the multiset {i_P(a) : a ∈ A, ρ_P(a) = ρ_P}
on H_P = ∏_{p∈P} Z_p.

**Claim.** (J_{2,2,2}) ⇔ |A| = 195, and for every P and ρ_P the transform of N_{ρ_P} vanishes at
every character of H_P that is non-trivial in each coordinate of P.

*Proof sketch.* Take χ supported on P with all components of order p². By Galois it suffices to
take u_p = 1. Then Â(χ) = Σ_{ρ_P} (∏_{p∈P} ζ_{p²}^{ρ_p}) · N̂_{ρ_P}(ζ). The products
∏ ζ_{p²}^{ρ_p}, ρ_p < p, form a basis of Q(ζ_{∏p²}) over Q(ζ_{∏p}), since the degree is ∏p and the
fields are linearly disjoint. So each N̂_{ρ_P}(ζ) = 0; Galois conjugation then gives all
full-support characters. Conversely, if every coefficient vanishes, then so does the sum. ∎

What each level says:
- **|P| = 1:** for each digit ρ_p, the high parts i_p of the points of A with that digit are
  equidistributed on Z_p.
- **|P| = 2:** N_{ρ_P} on Z_p × Z_q is a non-negative vanishing sum of pq-th roots of unity. So it is
  a non-negative integer combination of "lines" (cosets of Z_p × 0 and 0 × Z_q) [paper: Lam–Leung,
  "On vanishing sums of roots of unity", J. Algebra 2000 — the p^a q^b case; not re-read this pass].
- **|P| = 3:** N_{ρ_π} is a 0/1 function (a point is determined by its digits and high parts) on
  Z_3 × Z_5 × Z_13 with Φ_195 | N. These are 0/1 vanishing sums of 195-th roots of unity.

### 2.3 Which shapes are forced: none beyond §2.2 [numerical: structure_test.py T3; own check]
- On the analogue Z_2 × Z_3 × Z_5 there are **146854** 0/1 functions with ĥ = 0 at every
  full-support character (exhaustive over the 2^22 free coordinates). **26640** of them are not
  disjoint unions of lines in any directions. The smallest has size 6:
  {(0,2,1), (0,2,2), (0,2,3), (0,2,4), (1,0,0), (1,1,0)}. This is the Lam–Leung example
  ζ_5 + ⋯ + ζ_5^4 + ζ_6 + ζ_6^5 = 0.
- In Z_3 × Z_5 × Z_13 the analogous set {(0,j,0) : j ≠ 0} ∪ {(i,0,k) : i, k ≠ 0} (size 28) has
  max |ĥ| = 4e-14 over the full-support characters (checked).
- So the full-P blocks are **not** forced to be unions of cosets of any subgroup. This is the
  Łaba–Londner / de Bruijn obstruction: three prime factors, where non-negative vanishing sums
  stop being sums of cycles.

### 2.4 Two reductions that do hold [own argument, unreviewed; tested, T5 and the j3dfs counts]
Let S_c be the statement "every a ∈ A has a_c ≡ 0 mod p_c". With 0 ∈ A, this is the same as all
a_c being congruent mod p_c.

- **(Lift)** S_c ⇔ ψ is the lift (x ↦ p_c·x on coordinate c) of a solution of
  (J_{(2,2,2)−e_c}).
  - Every prime ℓ ≤ n lies in T, so S_c gives ψ(ℓ)_c ∈ p_c Z_{p_c²}. A character of order p_c²
    evaluated on p_c·y is a character of order p_c of y, and this is the pass-20 monotonicity read
    backwards.
  - At n = 195 the three lower levels are (2,2,1) (NONE by rsearch and rsat), (2,1,2) and (1,2,2)
    (jdfs, every task UNSAT, pass 24). So **any (J_{2,2,2}) solution at 195 must be "genuine"**:
    in no S_c.
- **(Columns)** If A + K_c = A, where K_c is the order-p_c subgroup of coordinate c, then A lies
  in S_a for some a ≠ c.
  - Write A = A_0 ⊕ K_c. Since K_c + [0, p_c) = Z_{p_c²}, the tiling gives π(A_0) ⊕ Q' = the 2-D
    torus of the other two coordinates, where Q' is the 2-D brick.
  - By pass21 §2 steps 2–4 (with r trivial), π(A_0) is C- or D-type, so one of its coordinates is
    constant mod its prime. That residue is 0, since 0 ∈ A.
  - T5 tests this by SAT on Z_4 × Z_9 × Z_25, one run per c: no K_c-periodic tiling containing 0
    avoids both other S_a (all three runs UNSAT).

### 2.5 General brick tilings escape both reductions [numerical: structure_test.py T4]
Here is an explicit tiling (`mixed_tiling` in the script). Take a column of bricks over the
footprint [0,p) × [0,q) with z-offsets ≡ 1 mod r. Tile the rest as slabs of thickness r:
- slab 0: the x-band [p, p²) shifted by 1 in y;
- slab 1: the y-band [q, q²) shifted by 1 in x;
- other slabs: unshifted.

For both (2,3,5) and (3,5,13) this is a tiling, it contains 0 after translation, it lies in no S_c,
and it is K_c-periodic for no c. For (2,3,5) it also satisfies the Fourier definition.

So **no classification of brick tilings into "lift or column" types exists.** Excluding (J_{2,2,2})
needs the homomorphism (multiplicative) structure of A = ψ(T), which is what the search supplies.

### 2.6 Empirical: solutions are lifts [numerical: j3dfs --genuine / --genmask, logs/genuine30.log, genmask30.log]
(The logs named in this heading are packed in `cited.tar.gz`, see SUMMARY.md.)
- **n = 30** (Z_4 × Z_9 × Z_25), all ψ counted (`--alllarge --count`): (J_{2,2,2}) has 344448
  solutions, and **0** of them are genuine.
  - Mask counts: 15360 solutions are non-lift in the 5-coordinate. All of those are lifts in both
    the 2- and the 3-coordinate.
  - Every α at n = 30 with α_5 ≥ 2 and at least two levels ≥ 2 has 0 genuine solutions:
    (2,1,2), (1,2,2), (3,2,2), (2,2,3), (3,3,2).
  - By contrast, (2,2,1), (2,1,1), (1,2,1) and (3,2,1) do have genuine solutions
    (69888, 77952, 76032 and 360960 respectively).
- **n = 105** (Z_9 × Z_25 × Z_49), `--genuine`: **40872 of 40885 tasks finished, 0 SAT**. The other 13
  tasks are being rerun with no time limit (PID 18388). Plain (J_{2,2,2}) at n = 105 is SAT, but the
  witness found (task 494) is a full lift of (1,1,1).
- **Conjecture (unreviewed, numerical support at n = 30 only, plus 105 if the 13 tasks finish
  UNSAT):** every (J_{2,2,2}) solution is a lift. If it held at 195, then (2,2,2) would follow from
  the lower levels. No argument is known.

## 3. The solver `j3dfs.rs` (copy of ../pass22_jdfs/jdfs.rs, which is not modified)
- **General α.** G = Z_{p^ea} × Z_{q^eb} × Z_{r^ec}, used as cyclic Z_N via CRT. The brick is
  B^♭ = [0, p^{ea−1}) × [0, q^{eb−1}) × [0, r^{ec−1}).
- **Pruning (all necessary).**
  - Bricks ψ(m) + B, m ∈ T, are pairwise disjoint. This is the same rule brute_j uses.
  - Coverability: every uncovered cell must lie in a brick that fits in the uncovered cells. This
    is computed separably over the three axes as bitset dilations.
  - MRV domains as in jdfs.
- **Leaf.** The 19 large primes (each occurs only as itself) must **exactly tile** the uncovered
  cells. An exact-cover DFS decides this, so "SAT" means a full solution.
- **Tasks.** Same task split, ids and checkpoint format as jdfs/jsat. At (2,2,2), n = 195 there are
  123913 split-2 tasks, and the weights sum to 38025².
- **Flags.** `--genuine` / `--genmask K` keep only non-lift solutions in the masked coordinates.
- **Checker.** `check_j3.py` is check_j.py extended to three general levels. It checks (D) at every
  character of the allowed orders, (I), (T) with the 3-D brick, and (C), the colouring up to X.
- **Brute force.** `brute_j3.py` is brute_j.py with `--fix2/--fix3` in task coordinates. It covers
  the large primes by enumerating exact covers at the leaf (×L!), and Fourier-tests every candidate.

Build: `rustc -O -C target-cpu=native j3dfs.rs -o j3dfs.exe` (the .exe and .pdb are gitignored).

### Validation (logs in `logs/`, packed in `cited.tar.gz`, see SUMMARY.md)
1. **Counts** (`val_counts.sh` → `val_counts.log`): all 22 count instances of pass21/22 match the
   known brute/jsat/jdfs values exactly, at split 0 and as split-2 weighted sums. These include
   n = 30 (1,1,1) = 105216 and (2,1,1) = 183168.
2. **(2,2,2) against independent brute force, per task** (`cmp_brute30.sh` →
   `cmp_brute30_nonzero.log`, `cmp_brute30_zero.log`): at n = 30, all **72** tasks with nonzero
   j3dfs count, plus **296** sampled zero tasks, give identical counts. Every brute candidate passed
   the Fourier definition (0 failures).
3. **Against jdfs, per task SAT/UNSAT, α_r = 1** (`cmp_jdfs30.log`): n = 30 for (3,2,1), (2,3,1),
   (2,1,2) and (1,2,2). That is 10694 tasks, with SAT counts 84/86/54/58 equal in both programs and
   0 disagreements.
4. **Positive controls (2,2,2)** (`witness_checks.log`, check_j3 with X = 5000):
   - n = 30: `out/c30_222/wit_task_324.txt` (in `cited.tar.gz`), PASS (max |Â| = 4.6e-15 over 440 characters);
   - n = 105: `out/c105_222/wit_task_494.txt` (in `cited.tar.gz`), PASS (1.7e-14 over 6320 characters, found in 0.8 s).
   - Two corrupted copies (`wit/bad*_c105_222.txt` (in `cited.tar.gz`)) are rejected.
5. **Structure tests** (`structure_test.py 20` → `structure_test.log`, about 5 min):
   - T1/T2: 79 sets (20 random tilings plus perturbations) where Fourier = tiling = block hierarchy
     on every set;
   - T3, T4, T5 as quoted in §2.

## 4. n = 195 run (split 2, 4 threads, `--tlimit 60`)
**Snapshot at hand-off: 87008 of 123913 tasks attempted. 86962 done, all UNSAT. 0 SAT. 46 TIMEOUT**
[numerical: j3dfs, single program, partial].
- The timeouts are all in ψ(2) groups whose 13-coordinate is 13, i.e. ψ(2) ∈ 13Z_169 there:
  34 in (0,0,13), 7 in (0,5,13), 3 in (0,1,13) and 2 in (1,0,13). This is where lifts of (2,2,1)
  live.
- A 1 ms probe of 116162 tasks: 114035 (98.2%) are refuted immediately. The hard part is about
  2k tasks, concentrated in the groups (·,·,13) and (3,5,·).
- Node rate is roughly 3·10³–10⁵ nodes/s per thread, depending on the task.
- Remaining work is ~38k tasks in the first sweep (mostly trivial; minutes), then the TIMEOUT tasks
  with no limit. Their cost is **unknown**: some exceed 60 s × 4 threads on a shared machine, and
  hours or more is possible.

Processes (`logs/pids.txt` (in `cited.tar.gz`)):
- **26164**: the first sweep (`run195.ps1 -Threads 4 -TLimit 60 -Tag run1`).
- **18032**: a PowerShell waiter (`chain195.ps1`). When 26164 exits, it starts
  `run195.ps1 -Threads 4 -TLimit 0 -Tag run2`, which retries the TIMEOUT tasks with no limit.
- **18388**: the n = 105 `--genuine` resume (1 thread).

Total threads: at most 5.

Resume or inspect, in PowerShell from this directory:
```
.\run195.ps1 -Threads 4 -TLimit 0 -Tag run3      # resumes from out\n195_222\ck.txt (skips done tasks)
j3dfs.exe 195 3 2 5 2 13 2 --split 2 --threads 4 --tlimit 0 --ckpt out\n195_222\ck.txt --witdir out\n195_222
```
Progress (Git Bash):
`f=out/n195_222/ck.txt; grep -c ' done ' $f; grep -c ' SAT ' $f; grep -c TIMEOUT $f`.

Do not run two processes on the same ck.txt. Completion criterion: 123913 distinct task ids with a
`done` line, all UNSAT. A SAT line writes `out/n195_222/wit_task_<id>.txt`. That witness **must**
pass `python check_j3.py <wit> 5000` and then be reviewed. It would be a periodic colouring at 195.

## 5. If the hard tasks stall: cheaper next cases, and speed-ups
- **Speed-up specific to (2,2,2).** At 195 any solution is genuine (§2.4). Requiring, for each
  coordinate c, some prime value ≢ 0 mod p_c gives no pruning until the leaf. But the hard tasks
  all have ψ(2) ∈ 13Z in the 13-coordinate: these are the lift-like regions. Two options:
  - a branching rule that forces an early non-lift prime;
  - splitting the hard tasks further by ψ(5) (split 3).
- **Cheaper α (one coordinate equal to 1, so jdfs applies directly):** (4,2,1), (3,3,1), (2,4,1),
  (3,1,2), (1,3,2), (2,1,3) and (1,2,3).
  - Task counts grow roughly like |G|²/|Aut|. Pass 22 finished (3,2,1) (29415 tasks) and (2,3,1)
    (47685 tasks).
  - (3,3,1) and (4,2,1) should be similar in size, several ×10⁴ tasks. They can be run with
    `../pass22_jdfs/jdfs.exe 195 3 3 5 3 13` and `jdfs.exe 195 3 4 5 2 13`. Not measured this pass.
- **Next all-≥2 cases after (2,2,2):** (3,2,2), (2,3,2), (2,2,3). Use j3dfs with EA/EB/EC set; these
  are about 3–5× more tasks.

## 6. Verdict
- **Structure** [own argument, unreviewed]:
  - (J_{2,2,2}) is a brick tiling of the torus.
  - The block hierarchy of §2.2 is exact.
  - Blocks are not forced to be coset unions (Lam–Leung-type shapes exist).
  - Lifts (S_c) and column (K_c-periodic) solutions reduce to the lower levels, which are NONE at
    195.
  - General brick tilings escape both reductions, so no C/D-style theorem exists for (2,2,2).
- **Solver** [numerical]: exact counts on 22 known instances plus 368 per-task (2,2,2) brute-force
  comparisons; 10694 per-task agreements with jdfs; checked positive controls; rejected corrupted
  witnesses.
- **n = 195 (pass 25):** 123913 of 123913 tasks UNSAT, **no SAT** (run2 decided the 54 timeouts); weights sum to 38025². **NONE by one program (j3dfs)**; the second program `../pass25_j222b/cover.rs` is running.
