# pass25_j222b: an independent second solver for (J_{2,2,2}) at n = 195

Status: written 2026-11-29 by a pass-25 subagent. **Not reviewed.** Labels: [own argument,
unreviewed], [numerical: program]. Nothing here is proved. The n = 195 run was **still going** at
hand-off (§4).

The problem is (J_{2,2,2}) as defined in `../pass24_j222/README.md` §1 and `../pass20_descent/README.md` §3.
Find values ψ(ℓ) ∈ G = Z_9 × Z_25 × Z_169 for the primes ℓ ≤ 195, extended multiplicatively,
such that the translates ψ(m) + Q (m = 1..195, Q = [0,3) × [0,5) × [0,13)) are pairwise disjoint.
Since 195 · 195 = |G|, they then tile G.

`cover.rs` was written from that definition alone. I did **not** read `j3dfs.rs`, `check_j3.py` or
`brute_j3.py`. The last two were run only as black boxes.

## 1. Symmetry reduction [own argument, unreviewed; tested in §3]
**Claim.** Let U = (Z_9)^* × (Z_25)^* × (Z_169)^* act coordinatewise (|U| = 6 · 20 · 156 = 18720). If ψ is
a solution, then so is u·ψ for every u ∈ U.

*Proof.*
- u·ψ is again a homomorphism, and (u·ψ)(T) = u·A, where A = ψ({1..n}).
- Since |A| · |Q| = |G|, the condition A ⊕ Q = G holds iff 1_A * 1_Q ≡ 1. Taking transforms, this holds iff
  Â(k) · Q̂(k) = 0 for all k ≠ 0.
- Q̂(k) = ∏_i Σ_{x < p_i} e(k_i x / p_i²). The i-th factor vanishes iff k_i ≢ 0 and p_i | k_i. So the
  set of k where Â must vanish is {k ≠ 0 : every k_i is 0 or a unit}.
- That set is invariant under k ↦ u k, and Â_{uA}(k) = Â(u k). So A tiles iff u·A tiles. ∎

Other symmetries:
- Coordinatewise ±1 are the only automorphisms that preserve the difference set Q − Q itself
  (checked by hand: u·1 and u·(p−1) must both stay in (−p, p)).
- The larger group U is justified only through the Fourier argument above.
- No other symmetry is used, apart from the interchangeable-prime symmetry of §2, phase 2.

**Tasks.**
- U acts coordinatewise on (ψ(2), ψ(3)), so the orbits are products of orbits of (Z_{p²})^* on
  Z_{p²}². Each task is one orbit. Its representative is the lexicographically least pair in each
  coordinate, and its weight is the orbit size.
- At n = 195 this gives **123913 tasks with weights summing to 38025²**.
- The `--map` mode canonicalises j3dfs's (ψ(2), ψ(3)) under our action. Result: their 123913 tasks map
  **bijectively, with equal weights**, onto ours (`out/map195.txt` (in `cited.tar.gz`)). The same holds at n = 30
  (6290 tasks, `out/map30.txt` (in `cited.tar.gz`)).
- So the two decompositions coincide orbit for orbit, which gives a per-task comparison. This also
  checks j3dfs's own reduction from the outside.

## 2. Search (`cover.rs`)
- **Task start.** Fix ψ(2), ψ(3) and place the 25 bricks of the {2,3}-smooth m ≤ 195. If any two
  overlap, the task is UNSAT with 0 nodes; this happens for about 85% of tasks.
- **Phase 1** covers the primes ℓ with ℓ² ≤ n other than 2 and 3, i.e. 5, 7, 11, 13.
  - They are assigned in a **static** order. Each one gets a full scan of G, and every element
    ℓ^e·s whose cofactor s is already known is placed.
  - Prunes:
    - (a) every free cell lies in some free translate of Q (separable erosion and box-sum);
    - (b) forward check: every unassigned prime keeps enough values. Its known elements must fit,
      and a class of r interchangeable primes needs ≥ r values.
  - The default order is increasing (5, 7, 11, 13). Decreasing (13, 11, 7, 5; `COVER_P1DEC=1`) was
    tried first, as the brief suggested. It was far slower: 0 of 28 hard tasks finished within 20 s,
    against 23 of 28 for increasing (`out/h_dec.txt` (in `cited.tar.gz`), `out/h_inc.txt` (in `cited.tar.gz`)).
- **Phase 2** covers the primes ℓ with ℓ² > n.
  - Every m ≤ n contains at most one such prime, with exponent 1. So ψ(ℓ·s) = ψ(ℓ) + ψ(s), with ψ(s)
    already known, and the rest is an **exact cover**. The columns are the free cells; the rows are
    (ℓ, v), each covering ∪_{s ≤ n/ℓ} (v + ψ(s) + Q).
  - **Branching is on cells, not primes.** Take the free cell with the fewest feasible rows covering
    it (exact counts: a feasibility domain per prime class, then a box-sum). Branch on which
    (prime, element ℓ·s, offset q) covers it.
  - The one exception: a class with exactly one prime left is used as a column if its domain is
    smaller (DLX "minimum column").
  - **Interchangeable primes.** Primes with equal k = ⌊n/ℓ⌋ have identical constraints (element set
    ℓ·{1..k}). We branch only on the first unused prime of each class. The classes at 195 are
    (k: size) = 11:1, 10:1, 8:1, 6:2, 5:1, 4:3, 3:3, 2:7, 1:19. Count mode multiplies by ∏ size!.
    `--labeled` turns this off.
  - "SAT" means every prime is assigned and G is fully covered (asserted).
- **Differences from j3dfs, as far as I know it from its README.**
  - j3dfs branches on primes by dynamic MRV and finishes with an exact-cover leaf over the 19 large
    primes.
  - cover.exe uses a static prime order in phase 1, and cell-based exact cover over **all 38 primes
    above √195** in phase 2, with the prime-class symmetry.
  - The node counts differ on every deep task.
  - On tasks refuted at depth 1, the node counts are **equal**. Example: j3dfs task 120557, 215
    nodes in both programs. Those counts are fixed by the mathematics, not by either program: they
    equal the number of feasible ψ(5) values, each refuted immediately.
  - Honest caveat: in phase 1, the increasing static order is probably close to what MRV picks
    (5 first). Phase 1 is therefore the least independent part.

Build: `rustc -O -C target-cpu=native cover.rs -o cover.exe` (the .exe and .pdb are not to be committed).
`cover_run.exe` is a frozen copy used by the n = 195 run. `cover_fix.exe` is the same code plus the
`COVER_FIX` test hook.

## 3. Validation (all commands from this directory, Git Bash)
1. **Counts** (`./val_counts_b.sh` → `logs/val_counts_b_final.log` (in `cited.tar.gz`)): **23/23 OK.**
   - These are the 22 instances of `../pass24_j222/val_counts.sh` plus (2,2,2) at n = 30
     (344448, pass24 §2.6).
   - Each instance runs three ways: split 0 (no symmetry at all), split 2 (weighted orbit sum), and
     split 2 `--labeled` (no class symmetry).
   - So the U-symmetry and the class symmetry are each tested against no-symmetry runs on 23 instances.
2. **Per task against j3dfs at n = 30** (`./cover.exe 30 2 2 3 2 5 2 --count --threads 8 --ckpt
   out/cnt30.txt`, in `cited.tar.gz`; then compared through `out/map30.txt` (in `cited.tar.gz`)): 6290 tasks, **0 disagreements** in count.
   72 tasks are nonzero.
3. **Per task against the black-box brute force** (`./cmp_brute30_b.sh` → `logs/cmp_brute30_b.log` (in `cited.tar.gz`)):
   all 72 nonzero tasks plus 100 random zero tasks give **172/172 equal counts**. Every brute
   candidate passed the Fourier definition (fail=0).
4. **Own witness checker** `wcheck.py`. It checks the homomorphism, exact tiling by cell count, and
   Â = 0 at every allowed character.
   - Positive controls:
     - n = 30: `out/c30/wit_task_1360.txt` (in `cited.tar.gz`), found in 0.004 s, PASS (440 characters, 1.6e-13);
     - pass24's `wit_task_494` (105) and `wit_task_324` (30) (in `../pass24_j222/cited.tar.gz`) PASS.
   - Negative controls FAIL as expected:
     - `out/bad1_c30.txt` (in `cited.tar.gz`) (ψ(5) altered);
     - `out/bad2_c30.txt` (in `cited.tar.gz`) (ψ(7) and ψ(11) swapped);
     - pass24's `wit/bad_c105_222.txt` and `bad2_c105_222.txt` (in `../pass24_j222/cited.tar.gz`).
5. **n = 105 positive control.**
   - With ψ(5), ψ(7) fixed to the values of pass24's witness
     (`COVER_FIX="5=6,20,28;7=6,10,21" ./cover_fix.exe 105 3 2 5 2 7 2 --only 182 --witdir out/c105`),
     phase 2 finds a solution in 24 nodes. It is a **different** witness from pass24's (ψ(11), ψ(13),
     ψ(17), … differ).
   - `out/c105/wit_task_182.txt` (in `cited.tar.gz`) PASSES both `wcheck.py` and pass24's `check_j3.py … 5000`.
   - **Weakness:** without the fix, task 182 did not reach SAT within 100 s (46k phase-2 nodes in
     the first, dead, phase-1 leaf). j3dfs needed 0.8 s.
   - A 1500 s unfixed run (`logs/c105_unfixed_task182.log` (in `cited.tar.gz`)) was still running at hand-off and was killed
     with the session, so this control is unresolved.
6. **Symmetry, per task.** The weight-preserving bijection with j3dfs's tasks (§1) holds at n = 30 and 195.

## 4. n = 195 run [numerical: cover.exe, partial]
- **Command.** `run195.sh`: sweep 1 `--tlimit 30`, then sweep 2 `--tlimit 0` on the rest, 14 threads,
  checkpoint `out/n195/ck.txt`.
- **Launch.** Started detached 2026-11-29 12:00 by
  `Start-Process 'C:\Program Files\Git\bin\bash.exe' -ArgumentList <dir>/run195.sh` (PIDs in
  `logs/pids.txt` (in `cited.tar.gz`); the sweep-1 cover_run.exe is 35244).
- An accidental duplicate run was killed in the first minutes. It left a few duplicate lines in
  ck.txt, which are harmless because readers take distinct ids. It also left a stale
  `logs/n195_sweep2.log` (in `cited.tar.gz`), which the real sweep 2 overwrites.
- **Snapshot at 12:13 (of an uncommitted checkpoint; not checkable from the repo): 20981 of 123913 tasks done, all UNSAT, 0 SAT, 0 disagreements with j3dfs,
  260 pending after TIMEOUT(30 s).** The timeouts are mostly in the ψ(2) groups (0,1,13), (0,0,13)
  and (0,5,13), the same lift-like region where j3dfs timed out.
- **Speed and ETA.**
  - On tasks where j3dfs needed > 0.5 s, cover.exe is about 5× slower (median; IQR 2.3–10×,
    150 tasks).
  - j3dfs's whole run took 31k task-seconds, and its longest task 2351 s.
  - Projection: about 150k CPU-s in total, roughly 3 h of wall time on 14 threads for the bulk. The
    tail (single tasks maybe 10⁴ s each) could push completion to **3–8 h. This is uncertain.**
  - A 3000-task random sample (`out/sample195.txt` (in `cited.tar.gz`), older decreasing-order binary, 5 s limit):
    2555 tasks were refuted at task start, 341 cheaply, 104 timed out.
- **Progress** (Git Bash, this directory): `python cmp_j3dfs.py`. It prints done/total, the weight
  done, SAT/UNSAT, pending timeouts and per-task disagreements with j3dfs.
- **Resume** (if the run died; never two copies on one ck.txt): `./run195.sh`, or
  `./cover_run.exe 195 3 2 5 2 13 2 --split 2 --threads 14 --tlimit 0 --ckpt out/n195/ck.txt --witdir out/n195`.
- **Completion criterion.** 123913 distinct ids with a `done` line. Any `SAT` line writes
  `out/n195/wit_task_<id>.txt`, which must pass `python wcheck.py` and `check_j3.py`, and then be
  reviewed.

## 5. Verdict
- **Independence.** The following are independent of j3dfs: the code (written from the definition),
  the symmetry derivation, the phase-2 search (cell-based exact cover, prime-class symmetry) and the
  witness checker.
  - Phase 1 is a static-order prime assignment with prunes of the same kind as j3dfs's (fit and
    coverability), and is the least independent part.
  - The task decomposition coincides with j3dfs's, but was derived separately and shown to match
    by an explicit bijection.
- **Correctness evidence.**
  - 23 exact count instances, three symmetry settings each;
  - 6290 per-task counts against j3dfs and 172 against the brute force;
  - checked positive witnesses at n = 30 and 105, and rejected corrupted ones.
- **Known weaknesses.** cover.exe is about 5× slower than j3dfs. It also failed to reach the n = 105
  SAT within 100 s without help, so it is a weaker SAT-finder in phase 2. That does not affect
  soundness of UNSAT, which the counts test.
- **n = 195:** partial and agreeing so far (20981/123913, all UNSAT). **Not decided by this program yet.**
