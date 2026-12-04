# pass21_jalpha: a SAT solver for the finite problems (J_α) at n = 195

Status: written 2026-11-29 by a pass-21 subagent. **Not reviewed.** Labels: [own argument,
unreviewed], [numerical: script].

**Result in one line: UNFINISHED for all four targets.** The solver is validated by positive
controls, by counts that match an independent brute force, and by a checker that tests the
definition directly. At n = 195 every finished task is UNSAT, and no SAT task was found. But only a
small fraction of the tasks finished (§4). **No α was decided.** Two further points:
- The negative control (α = (1,1,1), the multiplicative case, already known NONE) did not finish
  either.
- This SAT encoding is slow on these systems, even on the easiest one.

Targets: α = (3,2,1), (2,3,1), (2,1,2), (1,2,2). The coordinates are ordered (α_3, α_5, α_13). The
definition of (J_α) is in `../pass20_descent/README.md` §3.

## 1. Files

- `jsat.py`: the CNF encoding. It is a copy of `../pass17_R_sat/rsat.py`, generalised from
  Z_{p²} × Z_{q²} × Z_r to Z_{p^ea} × Z_{q^eb} × Z_r. The residues mod p (resp. mod q) become
  residues mod p^(ea−1) (resp. mod q^(eb−1)). With ea = eb = 2 it is rsat.py.
  - Changes from rsat.py:
    - the fast orbit computation is coordinatewise (Aut(G) is a direct product of the unit
      groups);
    - `JSAT_TLIMIT=<s>` (environment variable) sets a per-task wall-clock limit. An interrupted
      task writes `timeout_<id>.txt`, which is **not** a checkpoint, so a resume retries it;
    - the witness header is `n p ea q eb r`.
  - Usage: `python jsat.py N P EA Q EB R [--split 0|1|2] [--procs K] [--solver glucose4]
    [--outdir DIR] [--first] [--alllarge --count]`. Here R is the prime with α_R = 1.
- `check_j.py`: witness checker written from the definition, independent of the encoding. It
  checks:
  - (D) Â(χ) = 0 at **every** character χ ≠ 1 whose components have order 1 or p^{α_p}. This uses
    floating point with acceptance threshold |Â| < 0.5 at all conjugates. That is rigorous up to
    float error: Â(χ) is an algebraic integer, and its norm is the product of its conjugates, so a
    nonzero value has some conjugate of absolute value ≥ 1.
  - (I) injectivity.
  - (T) A ⊕ B^♭ = G.
  - (C) the induced colouring of [1, X] (a, 2a, …, na distinct).
- `brute_j.py`: an independent brute-force counter. It works in cyclic Z_M with integers mod M and
  CRT, with no coordinates, no large-prime elimination and no C/D theory. It runs a DFS over all
  prime values. Pruning uses only "translates a + B^♭ pairwise disjoint". Every complete candidate
  is then tested against the definition (D).
- `jsummarize.py`: progress of a split-2 run (done / timed out / per ψ(2) group).
- `logs/`, `out/` (checkpoints and witnesses), and `wit/` (deliberately corrupted witnesses).
  The unfinished n = 195 checkpoints `out/n195_*` are not committed (`.gitignore`) until the
  runs finish; they stay on the explorer's disk so the runs can resume.

## 2. Why the fibre encoding is exact for these α [own argument, unreviewed]

All four targets have exactly one coordinate r ∈ {3, 5, 13} with α_r = 1. Write the other two as
(p, a), (q, b), with a, b ≥ 1. Put G = Z_{p^a} × Z_{q^b} × Z_r, K_p = p^{a−1} Z_{p^a} and
K_q = q^{b−1} Z_{q^b}.

1. **Fibres separate.** The orders allowed on Z_r are {1, r}, which is all characters of Z_r. As in
   pass-20 §4, (J_α) is then equivalent to the following: every fibre A_k = ψ(T) ∩ (· × · × {k})
   has |A_k| = pq, and Â_k(χ) = 0 for χ on Z_{p^a} × Z_{q^b} of orders (p^a, 1), (1, q^b) and
   (p^a, q^b).
2. **Blocks.** Write x = ρ + p^{a−1} i and y = σ + q^{b−1} j, with ρ < p^{a−1}, σ < q^{b−1},
   i < p and j < q. Use the linear disjointness of the bases {ζ_{p^a}^ρ ζ_{q^b}^σ} over
   Q(ζ_p, ζ_q). The (p^a, q^b) condition then says that, for each block (ρ, σ), the 0/1 function
   h(i, j) on Z_p × Z_q has transform zero off the axes, i.e. h(i, j) = u(i) + v(j).
   - A 0/1 function of that form depends on one variable only, since otherwise it takes three
     values.
   - So each block is a union of K_q-cosets (lines with i fixed) or a union of K_p-cosets
     (j fixed).
3. **Size.** Let s be the number of K_p-cosets and t the number of K_q-cosets. Then
   s·p + t·q = pq with gcd(p, q) = 1, which forces (s, t) = (q, 0) or (0, p). A full block counts
   as either.
4. **Marginals.** Take type C (q cosets of K_p). The (1, q^b) condition says that the multiset of
   the q y-values has equal counts on every K_q-coset class. With q values in total, they form
   exactly one coset s + K_q.
   - So **C-type**: A_k = ⋃_{j<q} (x_j + K_p) × {s + q^{b−1} j}.
   - **D-type** is symmetric.
   - Conversely, both shapes satisfy all three conditions: K_p-cosets kill the order-p^a
     characters, and a K_q-coset of y-values kills (1, q^b).
5. **Equivalence with the encoding.** "Injective, and every fibre C-consistent or D-consistent"
   (rsat's R1 + R2′ with mod p → mod p^{a−1} and mod q → mod q^{b−1}) is equivalent to every
   fibre having one of these shapes, by rsat's argument. Each consistent fibre has ≤ pq points,
   and there are n = pqr points in total.

**Large-prime elimination and completion** are as in rsat. A consistent partial fibre lies in a
full shape with pq slots, so there are n slots in total and the free slots equal the number of
eliminated primes > n/2. `Enc.complete` performs the completion, and `check_j.py` checks the
completed witness.

**Symmetry split** (as in rsat): tasks are (Aut(G)-orbit rep of ψ(2), Stab-orbit rep of ψ(3)).
- Check: the task weights sum to |G|² in every case. For example, (3,2,1) has 29415 tasks with
  weight 77000625 = 8775².
- For M = (9, 25, 13) the new orbit code gives exactly rsat's 9435 tasks.

## 3. Validation

**Counts against an independent brute force** [numerical: brute_j.py vs jsat.py `--alllarge
--count --split 0`]. These are two-prime cases (r = 1), counting all prime assignments. Logs:
`logs/brute_vs_jsat_tiny.log` (in `outputs.tar.gz`) and `logs/brute_vs_jsat_small2.log` (in `outputs.tar.gz`).

| n | α | brute | jsat |
|---|---|---|---|
| 6 | (2,2) (3,2) (2,3) (1,2) (2,1) (3,3) (1,1) | 30, 46, 66, 22, 18, 82, 10 | same |
| 10 | (2,2) (3,2) (1,2) (1,1) | 28, 44, 20, 20 | same |
| 14 | (1,1) (2,1) (1,2) | 624, 1368, 624 | same |
| 15 | (1,1) (2,1) (1,2) | 416, 896, 736 | same |
| 21 | (1,1) (2,1) | 9792, 13248 | same |

In every brute-force run, every complete packing candidate also passed the Fourier definition
(0 failures). For n = 21, α = (1,2), brute force timed out and jsat gave 9792. That case is not
compared.

**Positive controls** (SAT, three primes). Every witness passes `check_j.py` with X = 5000:
(D) max |Â| ≤ 2e-14 over all allowed characters, plus (I), (T) and (C). See
`logs/witness_checks.log` (in `cited.tar.gz`).

| n | primes | α | command | witness |
|---|---|---|---|---|
| 30 | (2,3,5) | (3,2,1) | `python jsat.py 30 2 3 3 2 5 --split 1 --first --solver glucose4 --outdir out/c30_321` | `out/c30_321/wit_task_1.txt` (in `cited.tar.gz`) |
| 30 | | (2,3,1) | `python jsat.py 30 2 2 3 3 5 ...` | `out/c30_231/wit_task_1.txt` (in `cited.tar.gz`) |
| 30 | | (2,1,2) | `python jsat.py 30 2 2 5 2 3 ...` | `out/c30_212/wit_task_4.txt` (in `cited.tar.gz`) |
| 30 | | (1,2,2) | `python jsat.py 30 3 2 5 2 2 ...` | `out/c30_122/wit_task_4.txt` (in `cited.tar.gz`) |
| 105 | (3,5,7) | (3,2,1) | `python jsat.py 105 3 3 5 2 7 --split 1 --first --solver glucose4 --outdir out/c105_321` (115 s) | `out/c105_321/wit_task_1.txt` (in `cited.tar.gz`) |
| 105 | | (2,3,1) | `JSAT_TLIMIT=60 python jsat.py 105 3 2 5 3 7 --split 2 --first --solver glucose4 --outdir out/c105_231s2` | `out/c105_231s2/wit_task_46.txt` (in `cited.tar.gz`) |
| 105 | | (2,1,2) | `JSAT_TLIMIT=60 python jsat.py 105 3 2 7 2 5 --split 2 --first ... --outdir out/c105_212s2` | `out/c105_212s2/wit_task_1093.txt` (in `cited.tar.gz`) |
| 105 | | (1,2,2) | `JSAT_TLIMIT=60 python jsat.py 105 5 2 7 2 3 --split 2 --first ... --outdir out/c105_122s2` | `out/c105_122s2/wit_task_833.txt` (in `cited.tar.gz`) |

- Caveat: by monotonicity, (J_α) ⇐ (J_β) for β ≤ α. So a control witness may be a lift of a
  lower-level solution. I did not test whether any of them is "genuine".
- With split 1 at n = 105, (2,3,1) did not finish task 1 within 600 s (`logs/ctl_c105_231.log` (in `outputs.tar.gz`)).
  Split 2 with a 60 s per-task limit found a witness in 146 s.

**Checker negative control.** Two corrupted copies of a valid witness are both rejected by
`check_j.py` (`wit/bad_c105_321.txt` (in `cited.tar.gz`): ψ(2) shifted; `wit/bad2_c105_321.txt` (in `cited.tar.gz`): ψ(193) shifted).

**Solver negative control: α = (1,1,1) at n = 195** (`python jsat.py 195 3 1 5 1 13 --split 2
--procs 2 --solver glucose4 --outdir out/neg195_111`). This is the multiplicative case, already
known NONE (FINITE_LEVEL §2.2 step 5).
- 23 of 525 tasks finished, all UNSAT; individual tasks took 250–340 s. Stopped by the time limit,
  so it is **unfinished**.
- So the only negative control completed is the checker one.
- The SAT encoding is slow even on this smallest member of the family.

## 4. n = 195 runs (all with `--split 2 --solver glucose4`, 1 process each, JSAT_TLIMIT=20)

Final status after pass 21 (about 23 min wall-clock per α, 1 process each). Full output is in
`logs/n195_summary_pass21.txt`. Run logs: `logs/n195_<α>_run1.log` and
`logs/n195_321_probe.log` (in `outputs.tar.gz`) (an earlier 1-process probe without a time limit).

| α | tasks | done (all UNSAT) | timed out (to retry) | complete ψ(2) groups |
|---|---|---|---|---|
| (3,2,1) | 29415 | 124 | 48 | 1 of 24: (0,0,0) |
| (2,3,1) | 47685 | 103 | 19 | 1 of 24: (0,0,0) |
| (2,1,2) | 23443 | 3627 | 14 | 4 of 18: (0,0,0), (0,0,1), (0,1,0), (0,1,1) |
| (1,2,2) | 36445 | 2674 | 20 | 4 of 18: (0,0,0), (0,0,1), (0,1,0), (0,1,1) |

[numerical: jsat.py, single program, partial]. **No SAT task. No α decided.** The fractions done
are 0.4%, 0.2%, 15% and 7%.

The per-task limit is enforced by `Solver.interrupt()` from a timer thread, and Glucose only checks
for an interrupt between search steps. Some tasks therefore overran the 20 s limit: the largest
recorded times are 88 s for (3,2,1) and 326 s for (2,3,1).

All ψ(2) groups whose first coordinate is nonzero are untouched. In Σ_R, the corresponding
groups (ψ_9(2) ≠ 0) were the hard ones.

## 5. Resume

Finished tasks are skipped, and timed-out tasks are retried. Raise `JSAT_TLIMIT`, or set it to 0
for no limit, to make progress on the hard tasks. Use `--procs K`, keeping K ≤ the cores allowed.

```
# from this directory (Git Bash syntax for the env var)
JSAT_TLIMIT=600 python jsat.py 195 3 3 5 2 13 --split 2 --procs 2 --solver glucose4 --outdir out/n195_321 > logs/n195_321_run2.log 2>&1   # (3,2,1)
JSAT_TLIMIT=600 python jsat.py 195 3 2 5 3 13 --split 2 --procs 2 --solver glucose4 --outdir out/n195_231 > logs/n195_231_run2.log 2>&1   # (2,3,1)
JSAT_TLIMIT=600 python jsat.py 195 3 2 13 2 5 --split 2 --procs 2 --solver glucose4 --outdir out/n195_212 > logs/n195_212_run2.log 2>&1   # (2,1,2)
JSAT_TLIMIT=600 python jsat.py 195 5 2 13 2 3 --split 2 --procs 2 --solver glucose4 --outdir out/n195_122 > logs/n195_122_run2.log 2>&1   # (1,2,2)
python jsat.py 195 3 1 5 1 13 --split 2 --procs 2 --solver glucose4 --outdir out/neg195_111 > logs/neg195_111_run2.log 2>&1              # negative control
python jsummarize.py out/n195_321 195 3 3 5 2 13    # etc., same parameters as the run
```

A SAT task writes `out/<dir>/wit_task_<id>.txt`. Check it with `python check_j.py <wit> 5000`
before believing it.

## 6. Verdict and recommendation

- **Decided: none.**
  - No SAT witness was found at n = 195. A SAT result would be a periodic colouring at 195, so it
    would need the full check above plus review.
  - No α is UNSAT-complete.
- What is solid [numerical]:
  - the encoding agrees with brute force on 19 small count instances;
  - eight positive controls pass a from-definition checker;
  - the checker rejects corrupted witnesses.
- **Recommendation.** Plain CNF/CDCL is the wrong tool for this family. Σ_R needed more than a
  day on 6–12 cores, and here even α = (1,1,1) takes minutes per task. The pure members
  (b_i^p) were settled quickly by the DFS programs `independent/dfs3` (around 1e6–1e7 nodes).
  The next step should be a DFS in the style of dfs3 with the C/D fibre rule of §2 as the
  fibre-completion test. Before using it at 195, it should be validated against `brute_j.py`
  and `jsat.py` on the small cases above.
