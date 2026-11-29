# Claims-and-evidence referee report on `FINITE_LEVEL.md` (pass 19)

Scope: does the document claim more than the repo shows? I did not read `notes/smooth-colouring.md`,
and I did not check the mathematics of the reduction (that is a separate referee's job).

## Verdict

The **main claim is supported by the raw files.** Every n = 195 row of the §3 table matches its raw
output: parts/tasks, NONE, node counts, CPU-seconds and header parameters. I checked this by hand,
independently of the audit script. I also re-ran three gtile7 parts and one complete dfs2 run from
freshly rebuilt sources, and they reproduced the stored node counts exactly. Nothing found BLOCKS
the PR.

There are 10 wording or evidence problems, almost all in the §4 controls and in how the audit is
described. F1 is the most serious: it is a wrong count of genuine controls under the document's own
definition, and it should be fixed before merge.

## What I checked

1. **Audit script.** `python audit_finite_level.py` ran in under 3 s and printed ALL CHECKS PASSED. I
   read the code. It does test that:
   - the part IDs are exactly 0..N−1;
   - every result is NONE;
   - the n/p/H/B header fields match, plus `split=k/N` per file in the 400-part directories;
   - dfs task ids are exactly 0..T−1, with no duplicates;
   - there are no `stopped=true` lines;
   - the final line is `result=NONE tasks_done=T/T`;
   - the dfs START lines carry the right `level`, `n`, `p` and `sym`.

   Its gaps are listed as F3.
2. **Independent spot-checks of all 19 rows, done without the script** (grep/awk/Python on the raw
   files):
   - All 7 single-file gtile outputs: 20 lines each, 20 distinct `top`/`split` values, 0 non-NONE
     lines. H, B and mode are as stated (Z9 rows: `B=0,1,2`, gtile6 in `mode=ext`; the others in
     `coset-of-qZ_{p^{i+1}}` with the correct q).
   - The hd243 and hd625 directories: 400 files each, 400 NONE, 400 distinct `split=i/400`, all
     with header `n=195 p=3 H=[243] B=coset-of-81Z243` and `n=195 p=5 H=[625] B=coset-of-125Z625`.
     They sum to 3 289 361 151 615 nodes / 407 509 s and 976 374 636 125 nodes / 99 665 s.
   - All 9 dfs logs: the distinct task count equals the START `tasks=` value. The summed per-task
     nodes are 1 303 209, 1 170 759, 991 639, 2 126 483, 5 190 829, 1 982 879, 9 086 412,
     20 505 873 and 7 889 005, all as in the table. `split=` matches §5 (3 for L1–L3, 2 for p3L4 and
     p5L3).
   - The resumed p5L3 log has 2 START lines and 11 149 distinct ids. Its final line says
     `nodes=6359594` (second run only), and the table's 7.89e6 is the per-task sum. This matches
     `pass9_runs.txt`.
   - dfs2 `--nosym` p=3: I decompressed `nosym_n195_p3_tasks.txt.gz` myself. It has 208 632
     distinct ids, exactly 0..208631, summing to 171 517 296 nodes, which agrees with the coverage
     file.
   - The `--first` set used for `nosymF`: `.err` shows 9 values for prime 2. These are the 16
     outputs of `orbit_reps3.py 195 3 2` minus the values removed by unary constraints, which is
     consistent.
3. **Reproducibility from source.**
   - I rebuilt `gtile7.rs` and re-ran Z27 split 1/20, hd625 part 27/400 and hd243 part 26/400. The
     node counts are identical to the stored files.
   - I rebuilt `dfs2.rs` and re-ran n=195 p=13 on 4 threads: NONE, 991 639 nodes, 28886/28886
     tasks, as stored.
   - `gtile7.exe` and `gtile7_p13.exe` have the same MD5, as claimed.
4. **Program independence.**
   - dfs2.rs and dfs3.rs use only `std`. There is no `mod`, `include!` or reference to gtile code.
     Each states "Written from the definition in that note only (gtile*.rs not consulted)".
   - gtile5/6/7 likewise use only `std`.
   - Both families search the same 25 primes ≤ 97 and complete with the 19 primes in (97, 195]. Both
     decide (b_i^p) for the same group in every row. The p=3 L1 gtile rows use the equivalent
     "complement of B={0,1,2} in Z9" formulation (`complements=3`).
   - I checked gtile7's coset test (`hh % q` constant per fibre, `hh / q` distinct), its split
     counter (deterministic depth-1 counter) and its h(2)/f(2) representatives. They match §3.
5. **Reproduction commands.** All scripts exist, and their argument parsing matches the commands:
   - gtile `key=value` parsers: `n`, `p`, `hd`, `B`, `limit`, `mode`, `split` (and `top` for
     gtile5);
   - dfs: positional `n p`, then `--level`, `--threads`, `--split`, `--log`, `--nosym`, `--first`;
   - `orbit_reps3.py n p level`;
   - the `run.sh` and `ctl_run.sh` paths resolve.

   Exceptions are F5 and F6.
6. **Controls.**
   - `dfs2_controls.txt`: 107 FOUND (62 for p=3, 31 for p=5, 14 for p=13) and 107 `DIRECT OK`.
   - `dfs3_controls.txt`: 101 FOUND (61, 37 and 3) and 101 `DIRECT3 OK`.
   - `dfs3_controls_L3.txt`: 58 FOUND / 58 OK.
   - The n=162 and 189 NONE results are correct.
   - hd243 `ctl_splits.txt`: 59/60 EXISTS, with 4/4/5 strong-genuine.
   - hd625 `ctl_splits.txt`: 52/80 EXISTS, with 16/4/0/16 strong-genuine, and all 52 are
     `DIRECT3 OK`.
   - The `symcheck*` PASS counts (17, 18) and `counts_L4p3_L3p5.txt` / `unitcounts.txt` agree with
     the brute force.
   - Consistency check: 4 of the hd625 n=40 gtile7 witnesses have a unit h(2), and the restricted
     dfs3 `genu` run FOUND at n=40. No n=50 gtile7 witness has a unit h(2), and `genu` is NONE at
     n=50. So there is no contradiction.
7. **Arithmetic.**
   - π(195) = 44, and 44 − 25 = 19 large primes.
   - The excluded set {1,3,9,27,81,5,25,125,13} matches the top levels 4, 3 and 1.
   - The numbers in §7 agree with §3.

## Findings

### F1. §4, row "p=3 L3": the "19 genuine witnesses" count is wrong by the document's own definition. Severity: fix wording before merge.

The claim is "hd=81: 19 genuine witnesses at n = 30, 60, 99, 180, all pass `check_general.py`".

- §4 defines *genuine* as "not the image of a lower-level solution" (`NOT_A_LIFT_strong`).
- `general/out/m27_hd81_controls.txt` classifies witnesses by the minimum v3 of the nonzero
  H-values.
  - A witness with min v3 = 1 has every h ∈ 3Z81. It is therefore a *plain lift* of a level-2
    solution (divide h by 3; fibres stay cosets), in the sense of `liftcheck3.py`.
  - min v3 = 2 is a lift of a level-1 solution.
- Only v3 = 0 witnesses can be genuine. The file gives:

  | n | v3 = 0 | v3 = 1 | v3 = 2 |
  |---|---|---|---|
  | 30 | 4 | 1 | 1 |
  | 60 | 3 | 1 | 3 |
  | 99 | 1 | 0 | 1 |
  | 180 | 0 | 0 | 6 |

- So there are **8** genuine witnesses (n = 30, 60, 99; none at n = 180), plus the n = 162 one.
- Separately, the file lists 21 witnesses with v3 < 3, not 19. Only 19 of them (15 + n=180 s0, s1,
  s5, s9) are recorded as passing `check_general.py`. n=180 s14 and s17 are not recorded as checked.
- The source of "19" is `composite_B.md` §6, which uses the weaker "H-values outside 27Z81".

Suggested fix: "hd=81: 8 genuine witnesses (v3 = 0) at n = 30, 60, 99, and 13 further non-level-0
lifts; the 19 recorded checks all pass `check_general.py`". The n=162 strict control is unaffected.

### F2. §4 controls whose raw output is not in the repo, while the document flags only hd=125. Severity: fix wording.

§4 and §7 flag only the hd=125 controls as "Raw output not found in the repo". The following §4
claims also have no raw file. They are recorded only in summaries (`composite_B.md` §6,
`general/out/m5_summary.txt`), or nowhere outside the journal:

- **p=3 L2 "hd=27 EXISTS for n = 30–180, witnesses checked".** No raw output exists. The note
  (`composite_B.md` §6) also says only the n = 99 and n = 180 witnesses were checked, so
  "witnesses checked" overstates it.
- **p=3 L1 "gtile5 agrees with gtile4 on existence for n = 3m, m ≤ 27 (except 18)".** I found no
  file in the repo, outside the journal, that records this.
- **p=3 L1 "gtile6 agrees with gtile5 for m ≤ 64; witnesses pass `check_general.py`".** This is
  only a sentence in `m5_summary.txt`. No raw output exists, and no p=3 witness check is recorded.
- **p=5, p=13 L1 positive controls** (n = 5m, m ≤ 29; n = 13m, m ≤ 11). These are only sentences in
  `m5_summary.txt`.

Suggested fix: mark these cells "(summary only, no raw output in repo)" as is done for hd=125, and
list them in §7. Alternatively, regenerate them. They take seconds to minutes.

### F3. Status line and §3: the audit does not check "every file listed in §3". Severity: fix wording, or extend the script.

The Status says the audit "checks every file listed in §3", and §3 says "**All checks pass.** No
TIMEOUT, EXISTS, FOUND or `stopped=true` occurs in any of these files."

- For the dfs2 `--nosym` row, the audit only *prints* the precomputed `nosym_n195_p3_coverage.txt`.
  It never reads `nosym_n195_p3_tasks.txt.gz`, and it checks nothing. The "stopped=true lines: 0"
  in that file cannot be verified from the repo: the task file has only `id nodes`, and the raw
  per-task logs are absent (see F4). I did verify the id set and node sum myself.
- The audit prints node counts and CPU-seconds but never compares them with the table.
- It does not check `mode=` (ext/coset), the denominator N in `split=i/N` for the 20-part files, the
  dfs START `split=`/`tasks=` against the table, or the `--first` restriction of the nosymF run. The
  `--first` restriction appears only in the `.err` file, not the log. These are all correct by my
  hand check.

Suggested fix: say "checks the 18 single-run outputs; the nosym row is checked only for task
coverage (by hand)". Better: add assertions for the nosym task file (ids 0..208631, node sum), for
expected node totals and task counts, and for `mode=`.

### F4. §3 and §6: the nosym provenance is overstated. Severity: fix wording.

§6 says: "The dfs2 `--nosym` p = 3 coverage is a merged per-task file from three runs. Only the last
run's raw log is in the repo."

That is not accurate. `nosym_n195_p3_part3.txt` contains only the header and the final summary line
(`tasks_done=208632/208632`). That count includes the skipped `--from 191265` tasks, so it is not
evidence of coverage. No per-task raw log of any of the three runs is in the repo. The only
per-task evidence is the derived `nosym_n195_p3_tasks.txt.gz` (id and node count only, with no
`stopped` field).

Suggested fix: "No raw per-task log of the three runs is in the repo; the merged `id nodes` file and
the three summary files are."

### F5. §5: `run5.sh` does not reproduce the cited file. Severity: fix wording.

§5 gives `sh run5.sh 9 0,1,2 20 50000000000` for `m3_pass2_gtile5_Z9_012.txt`.

`run5.sh` writes `out/g5_tmp_$i.txt` and never concatenates them, although its comment says
"append to out/m3_pass2_gtile5.txt". The command reproduces the 20 result lines, but not the cited
file.

Suggested fix: append `cat out/g5_tmp_*.txt > out/m3_pass2_gtile5_Z9_012.txt`, or fix the script.

### F6. §5: no reproduction command for the gtile6 ext-mode row. Severity: fix wording.

The §3 row `m3_gtile6_crosscheck_Z9_012.txt` (gtile6 `mode=ext`, `B=0,1,2`) has no §5 command.
gtile6 defaults to `p=5`, so `p=3` must be passed.

Suggested fix: add `sh run6.sh m3_gtile6_crosscheck_Z9_012 20 "n=195 p=3 hd=9 B=0,1,2"`.

### F7. §5: "All runs are deterministic" is too broad. Severity: fix wording.

The n = 195 results and node counts are deterministic: I confirmed this for 4 runs.

The controls are not. `ctl_run.sh` and the hd81/hd243 control runs use a wall-clock `timeout 60`.
Which splits finish therefore depends on the machine: the hd81 n=180 run had 13/20 parts killed by
the wall limit, and the hd625 n=45 run may vary too.

Suggested fix: "All n = 195 runs are deterministic; control runs under a wall-clock timeout are
not."

### F8. Labels: there is no explicit evidence label on the main claim or the §3 results; the status line and the step-1 label disagree. Severity: fix wording.

- "Labels used" (line 29–30) defines `[numerical: …]`, but no `[numerical: …]` label appears
  anywhere. The §1 "Claim (finite levels)" itself has no label.
  - Suggestion: label §1 as "[own argument, refereed (not /reviewed)] + [numerical: two program
    families, gtile7/dfs3, …]".
  - Suggestion: label each §3 top row "[numerical: gtile7 and dfs3, both with symmetry breaking]".
- The status line says each reduction step was read "twice (passes 6 and 12)". Step 1's label says
  "refereed once in pass 6". One of the two is wrong.
- §6 item 1, "Greenfeld–Tao show that periodicity fails in general in high dimension", carries no
  `[paper: …]` label or reference.

### F9. §2.2 step 3: Lemma C's evidence is described as brute force only. Severity: fix wording.

The text says "Lemma C was brute-forced exhaustively on … and by sampling…", which reads as if Lemma
C had only numerical support. In fact `composite_B.md` §1 gives a proof of Lemma C, and the brute
force is an extra check.

Suggested fix: "Lemma C (proved in `composite_B.md` §1; additionally brute-forced …)". This is
under-claiming, not over-claiming, but it misstates the evidence.

### F10. §3, symmetry soundness: the n-ranges overstate the symcheck coverage. Severity: fix wording.

The text says "PASS at p = 3 level 4 for n ≤ 21 and at p = 5 level 3 for n ≤ 30". The file has PASS
for p=3 L4 at n ∈ {6, 9, 12, 15, 18, 21} (n=3 absent) and for p=5 L3 at n ∈ {10, 15, 20, 30}.
**n = 25 is absent.** That is the only case with v5(K) = 1, where the lex-leader symmetry interacts
with a non-trivial p-part of K.

Suggested fix: list the exact n values.

## Not problems (checked and fine)

- "Two program families that share no code": confirmed. Both are std-only, and neither includes the
  other's code. The independence of authorship is self-attested in the dfs headers only. It is
  reasonable to say "written without reading gtile (per header)".
- The table's gtile5 symmetry description is correct (|f(2) reps| = 4, |h(2) reps| = 5). B-stabiliser
  = {±1}.
- The §7 discrepancy notes are accurate: 101 + 58 = 159, and 4.08e5 CPU-s.
- The scope statements in §6 (not periodic-free, no higher levels, no mixed m_π) are appropriately
  limited.
