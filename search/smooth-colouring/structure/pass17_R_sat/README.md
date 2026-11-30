# pass17_R_sat: an independent SAT program for Sigma_R (case R, cyclic H) at n = 195

Status: written 2026-11-28 by a pass-17 subagent. Not reviewed. This is a second program for the
system Sigma_R of `../pass16_R/SPEC.md`. It was written from SPEC.md only. `rsearch.rs`,
`brute_r.py` and `symcheck.py` were not read. `check_r.py` was only run, as an external checker.

**Result in one line: COMPLETE, NONE.** At n = 195 all 9435/9435 tasks are UNSAT, no SAT task,
no witness file (runs 1–5, `logs/n195_R_run{1..5}.log`; the run-log task lines 1404 + 218 + 7409 +
264 + 140 = 9435 are exactly the checkpoint ids; `python summarize.py out/n195_R 195 3 5 13` (after unpacking `out/n195_R.tar.gz`) →
`logs/n195_R_summary.txt`, all 18 ψ(2) groups COMPLETE; max task time 11150 s, total task time
457 097 s). Status updated pass 25 (2026-11-29). [numerical: second program, independent of
`rsearch.rs` (written from SPEC.md only), symmetry breaking, no proof certificate; unreviewed.] This
independently confirms the pass-16 NONE (`../pass16_R/`, `rsearch.rs`, 6831/6831 tasks), so Σ_R is
NONE by two programs; `../../audit_mixed15.py` C1 re-reads every checkpoint and log line. The
"n = 195" section below is the pass-17 snapshot.

## Files

- `rsat.py`: the CNF encoding, solved with pysat (CaDiCaL 1.9.5 or Glucose 4). It splits the
  problem into tasks, runs them in parallel and writes one checkpoint file per finished task.
- `check_own.py`: a small witness checker written from the definitions. It checks
  1. injectivity on [n];
  2. fibre size p·q and C- or D-consistency;
  3. that ψ(T) + (Q×{0}) = G, with all sums distinct;
  4. that the induced colouring χ(x) = the unique t ∈ T with ψ(x)+ψ(t) ∈ Q×{0} gives distinct
     colours to a, 2a, …, na for all na ≤ X.

  For (4), ψ(l) := 0 for primes l > n, which is allowed because ψ is any homomorphism. The proof
  that χ works: if χ(h+a1) = χ(h+a2) = t, then a1 − a2 ∈ (A−A) ∩ (B−B) = {0}.
- `summarize.py`: prints progress of a split-2 run (done/total, SAT/UNSAT, and which ψ(2) groups
  are complete).
- `logs/`: control logs and the n = 195 run logs. `out/`: checkpoints and witnesses.

## Encoding (G = Z_{p²} × Z_{q²} × Z_r, n = pqr; for n = 195, (p,q,r) = (3,5,13))

- **Elements.** Every a ∈ T' gets three one-hot blocks X[a][c][v], v ∈ Z_{M_c}, each exactly-one.
  Here T' = {1..n} minus the large primes l > n/2, which are eliminated (see below). ψ(1) = 0 is
  fixed by unit clauses.
- **Additivity.** A composite a gets ψ(a) = ψ(a/l) + ψ(l), with l the smallest prime factor. This
  is encoded per coordinate by clauses X[b][c][v1] ∧ X[l][c][v2] → X[a][c][v1+v2]. So ψ is
  determined by its values on primes, which are the free unknowns.
- **(R1) injectivity.** For every pair a < b in T' there are per-coordinate equality indicators
  E_c with X[a][c][v] ∧ X[b][c][v] → E_c, and the clause ¬E_0 ∨ ¬E_1 ∨ ¬E_2.
- **(R2′) consistency.** This is SPEC §2's equivalent form, used together with (R1). Each fibre
  k ∈ Z_r has type literals TC_k and TD_k, with TC_k ∨ TD_k. There are residue indicators
  rp[a] = ψ_0(a) mod p and rq[a] = ψ_1(a) mod q, each exactly-one.
  - TC_k forces one residue mod q for all Z_{q²}-coordinates in the fibre: an at-most-one
    selector Rc_k, with z ∧ TC ∧ rq=ρ → Rc_k[ρ].
  - TC_k also forces, for every row y, one residue mod p for the Z_{p²}-coordinates of the points
    in that row: an at-most-one selector Sc_{k,y}.
  - TD_k is the same with the roles of the two coordinates exchanged.
  - Here z = X[a][2][k] means "a lies in fibre k".
- **Options.**
  - `--onlyC` / `--onlyD` / both force the types. Both together means P-cosets only.
  - `--need C|D|CD` asks for some fibre with TC (resp. TD) that is not a P-coset. This is encoded
    as two points of that fibre with different residues mod p (resp. mod q). It is only
    meaningful with `--alllarge`.
  - `--card` adds an implied |fibre| ≤ pq bound. It was tried and did not help. It was not used
    for any result.
- **Large-prime elimination (exact, SPEC §4, re-proved here).**
  - A large prime l > n/2 occurs in T only as a = l.
  - Take a partial solution on T' that is injective and consistent. A C-consistent partial fibre
    lies inside some full C-translate: pick ρ from any placed point (or 0), and for each of the q
    rows y ≡ ρ, take the row's residue (or 0). Likewise for D. Each full shape has pq slots, so
    there are r·pq = n slots in total.
  - n − |T'| of the slots are free. That is exactly the number of large primes, so the large
    primes can be put into the free slots, which gives a full solution. The converse
    (restriction) is trivial.
  - `rsat.py` does this completion explicitly (`Enc.complete`) when it writes a witness. Both
    checkers then check the full witness.
  - `--alllarge` keeps the large primes as variables. It is used for the counting controls, which
    count full prime assignments.

## Symmetry breaking and task split (`--split 2`)

- **Aut(G).** G is cyclic of order 9·25·13 (the coordinates have pairwise coprime orders). Aut(G)
  is U(9) × U(25) × U(13), acting coordinatewise by multiplication by units u = (u0, u1, u2).
- **Σ_R is Aut(G)-invariant.**
  - φ∘ψ is again additive, and it is injective on [n] iff ψ is.
  - φ maps the Z13-fibre k onto the fibre u2·k.
  - On H, take a C-consistent set: all y ≡ ρ mod q, and rows with constant x mod p. Its image
    has all u1·y ≡ u1·ρ mod q. Points share a row iff their images share a row, because u1 is
    invertible mod q². Within a row, u0·x mod p is constant, because u0 is a unit mod p. So the
    image is C-consistent, and the same argument works for D.
- **Tasks.** Every solution can therefore be moved so that ψ(2) is a chosen representative g2 of
  its Aut(G)-orbit. Then, by an element of Stab(g2), ψ(3) can be moved to a representative of its
  Stab(g2)-orbit, without changing ψ(2).
- **Coverage.** The tasks are the pairs (g2, g3) of orbit representatives. They cover every
  solution up to Aut(G), so if every task is UNSAT, Σ_R is UNSAT.
- **Implementation.** The orbits are computed by brute force over the explicit unit groups
  (`orbit_reps_psi2`, `stab_orbit_reps`). At n = 195 there are 18 ψ(2) representatives and 9435
  tasks.
- **Solving.** Each worker builds the CNF once and solves each task under assumptions, fixing ψ(2)
  and ψ(3) to their one-hot literals. Learned clauses are kept across tasks, which is sound
  because only assumptions differ.
- **Checking the split.** The orbit weighting in `--count` (count × |orbit of (g2,g3)|) is a
  direct check of the split. It reproduces the no-symmetry count exactly (see the controls).

## Controls (all pass)

| control | command | result | expected (pass16 README) |
|---|---|---|---|
| fixed ψ(2)=(1,1,1), all | `python rsat.py 30 2 3 5 --alllarge --count --split 0 --fix2 1,1,1` | 960 | 960 |
| same, `--onlyC` | | 768 | 768 |
| ψ(2)=(2,3,1), all / `--onlyD` | `--fix2 2,3,1 [--onlyD]` | 8256 / 6000 | 8256 / 6000 |
| ψ(2)=(2,3,0), all | `--fix2 2,3,0` | 6144 | 6144 |
| n=30 (2,3,5), no symmetry, all | `python rsat.py 30 2 3 5 --alllarge --count --split 0` | 329088 | 329088 |
| n=30 (2,3,5), split-2 orbit-weighted: all / onlyC / onlyD / P | `python rsat.py 30 2 3 5 --alllarge --count --split 2 --procs 3 [--onlyC] [--onlyD]` | 329088 / 256896 / 222720 / 151296 | same |
| n=30 (2,3,5), need CD, weighted | `... --split 2 --need CD` | 768 | 768 |
| n=30 (3,5,2), weighted: all / onlyC / onlyD / P | `python rsat.py 30 3 5 2 --alllarge --count --split 2 --procs 3 [...]` | 196608 / 181248 / 120576 / 105216 | same |
| n=30 split 1 | `python rsat.py 30 2 3 5 --split 1 --outdir out/t30` | 10 SAT / 8 UNSAT ψ(2) orbits | (SAT expected) |
| n=105 any | `python rsat.py 105 3 5 7 --split 1 --first` | SAT in 1.6 s (`out/n105_any_wit.txt` (in `outputs.tar.gz`)) | SAT |
| n=105 genuine C | `python rsat.py 105 3 5 7 --split 1 --alllarge --need C --first --outdir out/n105_needC` | SAT, fibre types CPPPPPP (`out/n105_needC/wit_task_1.txt`) | SAT (genuine-C witness exists) |

- **Witness checks.** All 12 witnesses pass both `check_own.py` and `../pass16_R/check_r.py`, with
  X = 3000. `../pass16_R/wit/bad_w30.txt` is rejected by both (`logs/witness_checks.log`).
- **Logs.** The counts are in `logs/count_fix2_30.log`, `logs/count_sym_30.log`,
  `logs/count_sym_30_needCD.log` and `logs/count_nosym_30.log`.
- **What the counts mean.** They are counts of distinct prime-value assignments, found by
  enumeration with blocking clauses. Agreement with the independently obtained pass-16 counts
  checks the encoding of (R1), (R2) and additivity, including both orderings of (p, q).

## n = 195

```
# from this directory; resumable (finished tasks have out/n195_R/task_<id>.txt and are skipped;
# unpack out/n195_R.tar.gz from the repository root first, or every task is rerun)
python rsat.py 195 3 5 13 --split 2 --procs 6 --solver glucose4 --outdir out/n195_R > logs/n195_R_runN.log 2>&1
python summarize.py out/n195_R 195 3 5 13
```

- **Solvers.** Run 1 (`logs/n195_R_run1.log`) used cadical195 with 4 processes. Run 2
  (`logs/n195_R_run2.log`) used glucose4 with 6 processes. Glucose was about 4× faster on a hard
  task: 63 s against 224–282 s. Kissat did not finish within 400 s.
- **Timing.** Most tasks are trivially UNSAT, in under 0.1 s. A minority take 30–280 s each. The
  observed rate, about 100 tasks per 10 minutes on the hard groups, means the full 9435 tasks
  need many hours. That is far beyond this pass's 75-minute budget.
- **Progress.** The final status is in the section below, from `summarize.py`.

### Final status at the end of pass 17 (2026-11-28, 14:58)

```
tasks done 1622 / 9435 ; results {'UNSAT': 1622}
psi(2) rep (0, 0, 0) : 18 / 18 done  COMPLETE
psi(2) rep (0, 0, 1) : 117 / 117 done  COMPLETE
psi(2) rep (0, 1, 0) : 150 / 150 done  COMPLETE
psi(2) rep (0, 1, 1) : 975 / 975 done  COMPLETE
psi(2) rep (0, 5, 0) : 54 / 54 done  COMPLETE
psi(2) rep (0, 5, 1) : 308 / 351 done
psi(2) rep (1, 0, 0) : 0 / 54 done
psi(2) rep (1, 0, 1) : 0 / 351 done
psi(2) rep (1, 1, 0) : 0 / 450 done
psi(2) rep (1, 1, 1) : 0 / 2925 done
psi(2) rep (1, 5, 0) : 0 / 162 done
psi(2) rep (1, 5, 1) : 0 / 1053 done
psi(2) rep (3, 0, 0) : 0 / 30 done
psi(2) rep (3, 0, 1) : 0 / 195 done
psi(2) rep (3, 1, 0) : 0 / 250 done
psi(2) rep (3, 1, 1) : 0 / 1625 done
psi(2) rep (3, 5, 0) : 0 / 90 done
psi(2) rep (3, 5, 1) : 0 / 585 done
max task time 1029.7s, total task time 16335s
```

- **Progress.** 1622 of 9435 tasks are done, and all of them are UNSAT. No SAT task was found.
  The ψ(2) orbit groups (0,0,0), (0,0,1), (0,1,0), (0,1,1) and (0,5,0) are complete.
- **Remaining work.** 7813 tasks remain, among them all twelve groups with ψ_9(2) ≠ 0. The task
  times seen so far (up to 1030 s, total 16335 CPU-s for 1622 tasks) suggest about a day or more
  on 6 cores, unless the encoding is strengthened.
- **What this shows.** It is only a partial independent check of the pass-16 NONE: no
  disagreement so far, and five ψ(2) orbit groups confirmed completely. It is
  [numerical: second program, partial].
- **Resume.** Use the command above. Tasks already checkpointed are skipped. Tasks that were
  running when the run was stopped were not checkpointed, and are redone.

