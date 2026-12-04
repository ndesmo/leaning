# Finite-level negative result for n = 195 (P11, issue #31)

Status: written 2026-11-28 (explorer pass 18) as the document a PR is reviewed on. The reduction
steps were read by one independent referee subagent in passes 6 and 12, and in pass 19 by two fresh
referees (mathematics, and claims/evidence) who did not see the journal. None found an error that
blocks the claim; their wording findings are applied below (record in §8). The numerical results were
re-audited from the raw output files by `audit_finite_level.py` (§3 says exactly what it checks),
and in pass 19 the claims referee re-checked all 19 rows of §3 by hand and reproduced four runs'
node counts from freshly rebuilt binaries.

**This does not settle whether 195 is satisfactory.** It rules out one explicit family of periodic
colourings. See §6.

## 1. The claim

Let T = T_195 = {t(m) : 1 ≤ m ≤ 195} ⊂ Z^44, where t(m) is the exponent vector of m over the 44
primes ≤ 195. Let π = {3, 5, 13}. For a periodic tiling T ⊕ L = Z^44, let Per(L) be its group of
periods. For an integer m, m_π is the largest divisor of m whose prime factors are all in π.

**Claim (finite levels).** For every periodic tiling T_195 ⊕ L = Z^44, write
[Z^44 : Per(L)] = 195·m. Then

    m_π ∉ {1, 3, 9, 27, 81, 5, 25, 125, 13}.

Equivalently, no period lattice Λ of L (L + Λ = L, finite index) has index 195·m with m_π in that
set. (This equivalence uses that the excluded set is closed under divisors: for Λ ⊆ Per(L),
m_π(Λ) is a multiple of m_π(Per(L)). The reduction of §2 in fact gives the statement directly for
every period lattice Λ.) The part of m coprime to 195 is unrestricted.

Label: [numerical: two independent program families, §3], conditional on the reduction of §2
[own argument, refereed in passes 6, 12 and 19; not Lean-checked].

How this follows: by §2 such a tiling would give a solution of one of the finite problems (b_4^3),
(b_3^5) or (b_1^13). By §3 each of these has no solution, according to two independent program
families.

Labels used: [own argument, refereed in passes 6, 12 and 19; not Lean-checked] means one independent
referee subagent read the argument in passes 6 and 12, and in pass 19 two fresh referees who did not
see the journal (mathematics and claims/evidence, `structure/pass19_review/`) reviewed it; that
pass-19 review followed the /review protocol (two fresh subagents, findings fixed or rebutted, §8)
and is this document's /review. It is not a Lean check. [numerical: …] says which programs found
the result.

## 2. The objects searched, and the reduction to them

### 2.1 The finite problems

For p ∈ π and a level i ≥ 1:

> **(b_i^p)**: there is a homomorphism ψ: Z^44 → Z_{p^{i+1}} × Z_{195/p} that is injective on T,
> such that for every k ∈ Z_{195/p} the fibre ψ(T) ∩ (Z_{p^{i+1}} × {k}) has the form
> (c_k + p^i Z_{p^{i+1}}) × {k} for some c_k, where p^i Z_{p^{i+1}} is the unique subgroup of
> Z_{p^{i+1}} of order p.

Let (a) be the multiplicative case: some homomorphism ψ: Z^44 → Z_195 is bijective on T.

A homomorphism on Z^44 is fixed by its values on the 44 primes. So (b_i^p) is a finite constraint
problem: choose (h(q), f(q)) ∈ Z_{p^{i+1}} × Z_{195/p} for each prime q ≤ 195, extend additively,
and require injectivity on [195] and the coset condition on every fibre. This is exactly what
`independent/direct_check3.py` tests for a witness. The programs search the primes ≤ 97 and then
complete with the 19 primes in (97, 195]. Each of those primes occurs in only one m ≤ 195, so it
fills any remaining slot in a fibre.

The searched groups are:

| level | p = 3 | p = 5 | p = 13 |
|---|---|---|---|
| 1 | Z9 × Z65 | Z25 × Z39 | Z169 × Z15 |
| 2 | Z27 × Z65 | Z125 × Z39 | not searched |
| 3 | Z81 × Z65 | Z625 × Z39 | not searched |
| 4 | Z243 × Z65 | not searched | not searched |

### 2.2 The reduction chain

Each step is listed with where it is argued and its current label.

1. **Tiling ⇔ colouring setting.** A periodic tiling with period lattice Λ gives a factorisation
   φ(T) ⊕ B = G, where G = Z^44/Λ, φ is injective on T and |G| = 195·|B|. Conversely, such a
   factorisation gives a periodic tiling and hence an n = 195 colouring. See
   `structure/pass2.md` §2 (Lemma A) and `structure/prime_B_reduction.md` §0.
   [own argument, refereed in passes 6 and 19, including the removal of the part of |B| coprime
   to 195. That removal uses Horak–Kim Thm 8, quoted verbatim in `pass2.md` §1; `pass2.md` also
   gives a self-contained finite proof.] Note on `pass2.md` §2, Lemma A step 2: gcd(k, 195) = 1
   needs, besides k ≡ 1 mod e, that 3, 5 and 13 all divide e, which holds because 195 divides |G|.
2. **Quantifier.** If Λ ⊆ Per(L), then m(Λ) = m(Per(L))·[Per(L) : Λ]. So a statement about
   Per(L) with a divisor-closed excluded set of m_π values (as here) is equivalent to one about
   every period lattice. See the *Quantifier* paragraph of
   `structure/composite_B.md` §0, and `prime_B_reduction.md` §0 (corrected in pass 12).
   [own argument, refereed in passes 6, 12 and 19; not Lean-checked]
3. **Theorem 2 (prime-power reduction).** If m_π = p^a, then (a) holds, or a ≥ 1 and (b_a^p)
   holds. See `structure/composite_B.md` §3. The proof uses dilation D (argued in
   `prime_B_reduction.md` §1 and quoted from secondary sources in its §5), Lemma V (argued in
   `composite_B.md` §1) and Lemma C, which is also argued in `composite_B.md` §1 for every
   finite abelian p-group; the computations that follow are only sanity checks. Lemma C was
   brute-forced exhaustively on every group of
   order p² for p ∈ {3, 5} and every group of order 27, and by sampling on the five groups of order
   81 (Z81, Z27×Z3, Z9², Z9×Z3², Z3⁴). The sampled run never reached Z125, Z25×Z5 or Z5³, so no
   group of order 125 was tested (`composite_B.md` §6). The journal's pass-5 phrase "all groups of
   order p², p³ with p ∈ {3, 5}" overstates this. For |B| = p prime the same theorem is
   argued separately in `prime_B_reduction.md` §2–3. [own argument, refereed in passes 6, 12 and 19; not Lean-checked]
4. **Theorem 1 (monotone hierarchy).** (a) ⇒ (b_1^p) ⇒ (b_2^p) ⇒ …. Each step composes with the
   injective map x ↦ px. See `composite_B.md` §2. [own argument, refereed in passes 6, 12 and 19; not Lean-checked]
   So **one NONE at level i excludes every level ≤ i, and also (a).** The claim therefore rests on
   the three top runs (b_4^3), (b_3^5) and (b_1^13). The lower-level runs in §3 are consistency
   checks.
5. **Outcome (a)** is excluded by step 4 and the NONE results themselves. It is also excluded,
   independently, by Forcade–Pollington's computation as reported by CCP Thm 5.1
   [paper: CCP arXiv:1902.00446, Thm 5.1, quoted in `prime_B_reduction.md` §5; FP90 itself was not
   read]. The project's own multiplicative search agrees (`multiplicative/`).

Putting the chain together: suppose m_π = p^a with p^a in the claimed set. Then (a) or (b_a^p)
holds, and by Theorem 1 so does (b_{a_max}^p), where a_max = 4, 3 or 1 for p = 3, 5 or 13. That
contradicts §3.

## 3. Results at n = 195: every (p, level, group), every program

All of these were re-checked in pass 18 from the raw files by `python audit_finite_level.py`
(run from this directory). For every gtile file it checks: one `result=` line per part, the set of
parts is exactly 0..N−1, every result is NONE (gtile prints TIMEOUT if its node limit is hit and
EXISTS on a solution), and the n/p/H/B header fields are as expected. For every dfs log it checks:
every task id 0..T−1 occurs, there are no duplicates, every task line says `stopped=false`, and the
final line says `result=NONE tasks_done=T/T`. **All checks pass.** No TIMEOUT, EXISTS, FOUND or
`stopped=true` occurs in any of these files.

| p | level | G | program (family) | sym. breaking | parts / tasks | result | nodes | file |
|---|---|---|---|---|---|---|---|---|
| 3 | 1 | Z9×Z65 | gtile5 (G) | U(Z65) on f(2), B-stabiliser on h(2) | 20/20 top-level children | NONE | 2.54e9 | `general/out/m3_pass2_gtile5_Z9_012.txt` |
| 3 | 1 | Z9×Z65 | gtile6 ext mode (G) | yes | 20/20 | NONE | 2.10e9 | `general/out/m3_gtile6_crosscheck_Z9_012.txt` |
| 3 | 1 | Z9×Z65 | dfs2 (D) | lex-leader | 56186/56186 | NONE | 1.30e6 | `independent/out/dfs2_n195_p3.txt` |
| 3 | 1 | Z9×Z65 | dfs2 `--nosym` (D) | **none** | 208632/208632 (3 resumed runs, merged) | NONE | 1.72e8 | `independent/out/nosym_n195_p3_coverage.txt`, `nosym_n195_p3_tasks.txt.gz` |
| 3 | 2 | Z27×Z65 | gtile7 (G) | h(2) ∈ {0,1,p,…}, f(2) orbit-min | 20/20 | NONE | 1.40e10 | `general/out/m9_Z27_coset_n195.txt` |
| 3 | 2 | Z27×Z65 | dfs3 (D) | lex-leader | 132566/132566 | NONE | 2.13e6 | `independent/out/dfs3_n195_p3_L2.log.gz` |
| 3 | 2 | Z27×Z65 | dfs3 `--nosym --first` (D) | orbit reps for prime 2 only | 586589/586589 | NONE | 9.09e6 | `independent/out/p8/nosymF_n195_p3_L2.log.gz` |
| 3 | 3 | Z81×Z65 | gtile7 (G) | as above | 20/20 | NONE | 1.65e11 | `general/out/m27_Z81_coset_n195.txt` |
| 3 | 3 | Z81×Z65 | dfs3 (D) | lex-leader | 353378/353378 | NONE | 5.19e6 | `independent/out/dfs3_n195_p3_L3.log.gz` |
| **3** | **4** | **Z243×Z65** | **gtile7 (G)** | as above | **400/400** | **NONE** | 3.29e12 (4.08e5 CPU-s) | `general/out/g7_n195_hd243/part_*.txt`, in `parts.tar.gz` (read from the archive) |
| **3** | **4** | **Z243×Z65** | **dfs3 (D)** | lex-leader | **22703/22703** | **NONE** | 2.05e7 | `independent/out/p9/dfs3_n195_p3_L4_s2.log.gz` |
| 5 | 1 | Z25×Z39 | gtile6 coset mode (G) | yes | 20/20 | NONE | 3.03e9 | `general/out/m5_Z25_coset_n195.txt` |
| 5 | 1 | Z25×Z39 | dfs2 (D) | lex-leader | 45978/45978 | NONE | 1.17e6 | `independent/out/dfs2_n195_p5.txt` |
| 5 | 2 | Z125×Z39 | gtile7 (G) | as above | 20/20 | NONE | 3.39e10 | `general/out/m25_Z125_coset_n195.txt` |
| 5 | 2 | Z125×Z39 | dfs3 (D) | lex-leader | 118630/118630 | NONE | 1.98e6 | `independent/out/dfs3_n195_p5_L2.log.gz` |
| **5** | **3** | **Z625×Z39** | **gtile7 (G)** | as above | **400/400** | **NONE** | 9.76e11 (9.97e4 CPU-s) | `general/out/g7_n195_hd625/part_*.txt`, in `parts.tar.gz` (read from the archive) |
| **5** | **3** | **Z625×Z39** | **dfs3 (D)** | lex-leader | **11149/11149** (passes 8 and 9, one resumed log) | **NONE** | 7.89e6 | `independent/out/p9/dfs3_n195_p5_L3_s2.log.gz` |
| **13** | **1** | **Z169×Z15** | **gtile6 coset mode (G)** | yes | **20/20** | **NONE** | 1.11e10 | `general/out/m13_Z169_coset_n195.txt` |
| **13** | **1** | **Z169×Z15** | **dfs2 (D)** | lex-leader | **28886/28886** | **NONE** | 9.9e5 | `independent/out/dfs2_n195_p13.txt` |

Rows in bold are the three top runs that the claim rests on (§2.2 step 4).

**Program families.**
- (G) is gtile5/6/7 (`general/`). These share one search core: gtile7 is gtile6 with the coset
  modulus generalised.
- (D) is dfs2/dfs3 (`independent/`). They were written from the notes without reading gtile, and
  use a pairwise-difference formulation with forward checking.
- So every row has two programs that share no code.
- The hd = 243 and hd = 625 parts were run with `general/gtile7_p13.exe`, which is byte-identical to
  `general/gtile7.exe` (same MD5, checked in pass 18).

**Splitting.** gtile6/7 `split=i/N` keeps the depth-1 nodes whose counter is ≡ i mod N, so the N
parts together cover the tree. gtile5 `top=i` selects the i-th of the 20 symmetry-reduced top-level
children: |f(2) reps| = 4 and |h(2) reps| = 5, so 20 is all of them. dfs tasks are the prefixes of
the search to depth `--split`.

**Symmetry soundness.** The symmetries are units of Z_{p^{i+1}} × units of Z_{195/p}. They are
automorphisms of G that preserve the coset family, so γ∘ψ is a solution iff ψ is.
- gtile7 picks orbit representatives for (h(2), f(2)), one coordinate at a time. This is valid
  because the group is a product acting componentwise.
- dfs lex-leader was checked against exhaustive runs by orbit tests:
  - `independent/out/symcheck_small.txt`: 17 PASS for dfs2;
  - `symcheck3_small.txt`: 18 PASS at levels 2 and 3;
  - `p13/symcheck_L4p3_L3p5.txt`: PASS at p = 3 level 4 and at p = 5 level 3 for the values of n
    listed in that file (up to 21 and 30 respectively). Not every n in range was run: p = 5 level 3
    at n = 25 and p = 3 level 4 at n = 3 were not.
- Runs without (or with reduced) symmetry breaking at 195 exist only for p = 3 levels 1 and 2.

## 4. Controls

Positive controls are cases where a solution exists; the program must find one, and an independent
checker must accept it. A *genuine* witness at level i is one that is not the image of a lower-level
solution; `independent/liftcheck3.py` reports this as `NOT_A_LIFT_strong=True`. Negative controls
are cases with a known answer of NONE.

| level | gtile family | dfs family |
|---|---|---|
| p=3 L1 | gtile5 agrees with gtile4 on existence for n = 3m, m ≤ 27 (except 18); gtile6 agrees with gtile5 for m ≤ 64; witnesses pass `check_general.py` | 107 FOUND controls, all pass `direct_check.py` (`independent/out/dfs2_controls.txt`); counts match `brute_count.py` |
| p=3 L1, negative | n = 162, 189 NONE (`general/out/x162_p3.txt`, `x189_p3.txt`, both in `general/out/x_gtile6.tar.gz`) | NONE at n = 162 and 189, and NONE with `--nosym` at 162 (`symgap_summary.txt`) |
| p=5, p=13 L1 | positive for n = 5m (m ≤ 29, 5 ∤ m) and n = 13m (m ≤ 11); **no unrestricted NONE control at p = 5** | of the 107 dfs2 FOUND controls, 31 are p=5 and 14 are p=13 |
| p=3 L2 | hd=27 EXISTS for n = 30–180, witnesses checked; n = 162 NONE (`x162_hd27_g7.txt`, 20/20) | 61 p=3 FOUND (of 101 level-2 FOUND, `dfs3_controls.txt`); n = 189 FOUND at L2 (genuine, NONE at L1); n = 162 NONE (`dfs3_controls_extra.txt`) |
| p=5 L2 | hd=125 EXISTS for n = 50, 100, 145 (n = 100 witness checked). **Raw output not found in the repo; recorded only in `composite_B.md` §6** | 37 p=5 FOUND in `dfs3_controls.txt` |
| p=3 L3 | hd=81: 21 witnesses with smallest 3-adic valuation of an H-value below 3, at n = 30, 60, 99, 180; 19 are recorded as passing `check_general.py`. Only **8** are genuine in the sense above (valuation 0, at n = 30, 60, 99; none at n = 180); the others are lifts (corrected pass 19); **n = 162 strict control: L2 NONE, L3 EXISTS** (`m27_hd81_controls.txt`, `hd81_controls/`) | 58 FOUND (`dfs3_controls_L3.txt`); n = 162 genuine L3 witness (`p13/dfs3_162_3_L3.*`) |
| p=3 L4 | hd=243: 59/60 split runs EXISTS at n = 12, 30, 60, all pass `direct_check3.py`; 13 are genuine (4 at n=12, 4 at n=30, 5 at n=60) (`g7_n195_hd243/ctl_splits.txt`) | 16 genuine at n = 12–60 (`p13/ctl_genu_p3_L4.txt`); counts match `brute_count3b.py` (`p13/counts_L4p3_L3p5.txt`, `unitcounts.txt`; restricted zeros are negative controls) |
| p=5 L3 | **hd=625 (added pass 18): 52/80 split runs EXISTS at n = 25, 40, 45, 50; all 52 pass `direct_check3.py`; 36 are genuine (n = 25: 16, n = 40: 4, n = 50: 16; n = 45 found only lifts); a perturbed witness is rejected** (`g7_n195_hd625/ctl_splits.txt`, `ctl_run.sh`) | genuine at n = 25, 40, 45 (`p13/ctl_genu_p5_L3.txt`); counts match brute force for n ≤ 15 |
| p=13 L1 | positive n = 13m, m ≤ 11 | 14 dfs2 FOUND (above); 3 p=13 level-2 dfs3 FOUND. (`controls13.txt` holds the pass-4 CP-SAT model's controls, a third, inconclusive-at-195 program.) |

Gaps in the controls:
- Several §4 entries have no raw output file in the repo and rest on the journal only (found in
  pass 19): the hd = 125 controls; the hd = 27 controls (only the n = 99 and n = 180 witnesses were
  checked); "gtile5 agrees with gtile4, m ≤ 27 except 18"; "gtile6 agrees with gtile5, m ≤ 64";
  the p = 5 and p = 13 level-1 gtile positive controls.
- There is no unrestricted level-wise **negative** control at p = 5 at any level, and none at p = 13.
  - The only unrestricted NONE controls are p = 3 (n = 162, 189) and p = 2.
  - The restricted-count zeros of `p13/unitcounts.txt` are the only negative controls at p = 5.
- The p = 13 level-1 controls are mostly lifts of level-0 solutions (pass-12 audit).
- There is no strict-level control (NONE at level i−1, EXISTS at level i) above p = 3 level 3.

## 5. Reproduction

The n = 195 runs are deterministic (the control runs are not: they use a 60 s wall-clock
timeout). Node counts are reproducible for gtile; for dfs, the sum over tasks is reproducible. In
pass 19 the claims referee rebuilt gtile7.rs and dfs2.rs and reproduced the stored node counts of
gtile7 Z27 split 1/20, hd625 part 27/400, hd243 part 26/400 and the full dfs2 p = 13 run. Build
commands are in `README.md`.

Known gaps in this section: `run5.sh` writes `out/g5_tmp_*.txt` and does not concatenate them; the
cited `m3_pass2_gtile5_Z9_012.txt` is their concatenation (`cat out/g5_tmp_*.txt > ...` by hand).
No command is given for the gtile6 ext-mode row; gtile6 defaults to p = 5, so it must be run with
`p=3`.

```sh
# from search/smooth-colouring/general/   (gtile family)
rustc -O gtile5.rs -o gtile5.exe ; rustc -O gtile6.rs -o gtile6.exe ; rustc -O gtile7.rs -o gtile7.exe
cp gtile7.exe gtile7_p13.exe
sh run5.sh 9 0,1,2 20 50000000000                                         # p=3 L1 (gtile5)
sh run6.sh m5_Z25_coset_n195   20 "n=195 p=5  hd=25  mode=coset limit=100000000000"
sh run6.sh m13_Z169_coset_n195 20 "n=195 p=13 hd=169 mode=coset limit=100000000000"
sh run7.sh m9_Z27_coset_n195   20 "n=195 p=3 hd=27  mode=coset"          # limit omitted = unlimited
sh run7.sh m25_Z125_coset_n195 20 "n=195 p=5 hd=125 mode=coset"
sh run7.sh m27_Z81_coset_n195  20 "n=195 p=3 hd=81  mode=coset"
sh out/g7_n195_hd243/run.sh 14 400     # p=3 L4, ~4.1e5 CPU-s; resumable, skips finished parts
sh out/g7_n195_hd625/run.sh 14 400     # p=5 L3, ~1.0e5 CPU-s; resumable
sh out/g7_n195_hd625/ctl_run.sh "25 40 45 50" 60    # hd=625 controls (pass 18)

# from search/smooth-colouring/independent/   (dfs family)
rustc -O -C target-cpu=native dfs2.rs -o dfs2.exe ; rustc -O -C target-cpu=native dfs3.rs -o dfs3.exe
for P in 3 5 13; do ./dfs2.exe 195 $P --threads 20 --split 3 --log out/dfs2_n195_p$P.txt; done
./dfs3.exe 195 3 --level 2 --threads 18 --split 3 --log out/dfs3_n195_p3_L2.log
./dfs3.exe 195 3 --level 3 --threads 10 --split 3 --log out/dfs3_n195_p3_L3.log
./dfs3.exe 195 5 --level 2 --threads 10 --split 3 --log out/dfs3_n195_p5_L2.log
./dfs3.exe 195 3 --level 4 --threads 18 --split 2 --log out/p9/dfs3_n195_p3_L4_s2.log
./dfs3.exe 195 5 --level 3 --threads 18 --split 2 --log out/p9/dfs3_n195_p5_L3_s2.log   # ~6.5 min setup
R=$(python orbit_reps3.py 195 3 2); ./dfs3.exe 195 3 --level 2 --nosym --first $R --threads 21 --split 3 --log out/p8/nosymF_n195_p3_L2.log
# dfs2 --nosym at p=3: see out/symgap_summary.txt (three resumed runs, dfs2.exe and dfs2_dump.exe --from)

# from search/smooth-colouring/   (audit of all of the above)
python audit_finite_level.py
```

More detail: `independent/out/pass8_runs.txt`, `pass9_runs.txt` and `p13/README.md`, and
`general/out/m5_summary.txt`.

The original gtile6/7 runs at n = 195 used a `limit=` value. None of them reached it (no TIMEOUT),
so running with no limit reproduces the same result.

## 6. What this proves, and what it does not

It proves, if the reduction of §2 is right and the searches of §3 are correct:
- No periodic tiling of Z^44 by T_195, and hence no colouring obtained from such a tiling via
  Lemma A, has a period lattice of index 195·m with m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}.
- As a by-product, multiplicative colourings at 195 are excluded independently of FP90.

It does **not** prove:
1. **That 195 is not satisfactory.** Non-periodic tilings are untouched. No periodicity theorem for
   T_195 ⊂ Z^44 is known, and Greenfeld–Tao show that periodicity fails in general in high
   dimension.
2. Anything about **higher levels**: p = 3 with m_π = 3^a for a ≥ 5, p = 5 with a ≥ 4, and p = 13
   with a ≥ 2.
   - The hierarchy is strict in general: n = 162, p = 3 is NONE at levels 1 and 2 but EXISTS at
     level 3.
   - So the low-level NONEs say nothing about the higher levels.
   - The bound "level ≤ v_p(195/p) = 0" (Lemma S, `structure/pass8_level.md`) is a
     **[conjecture]**, refuted for general downsets (`structure/pass9_lemmaS.md`).
3. Anything about **mixed** m_π, where m_π is divisible by two or more of 3, 5 and 13 (15, 39, 45,
   …).
   - Partial work exists: Theorem 4, `structure/pass14_struct/NOTE.md`, reviewed once in
     `structure/pass17_review/`; the R search in `structure/pass16_R/` and `structure/pass17_R_sat/`;
     and the (c_{x,y}) searches in `structure/pass14_c22/`.
   - None of it is part of this claim.
4. The reduction has been read by one referee subagent in passes 6 and 12, and by two fresh
   referees in pass 19 (§8). It is not Lean-checked.
   - Dilation D is argued in the note [own argument, refereed in passes 6, 12 and 19; not Lean-checked]. The citations for D, Rédei and Sands come from secondary
     sources. Of these only D is used here. Horak–Kim Thm 8 (read in the original) is also cited in
     Lemma A, which `pass2.md` additionally argues directly [own argument, refereed in passes 6, 12
     and 19; not Lean-checked].
   - FP90 was not read, and it is not needed (§2.2 step 5).

**Residual risks in the numerics:**
- The two families agree, and every run is complete. A shared misreading of the definition of
  (b_i^p) is still possible in principle. The independent witness checker `direct_check3.py`
  accepts controls at every level and rejects perturbed witnesses, which argues against this.
- The top runs at 195 all use symmetry breaking. Only p = 3 levels 1 and 2 have runs at 195
  without, or with reduced, symmetry breaking.
- The dfs2 `--nosym` p = 3 coverage is a merged per-task file from three runs
  (`nosym_n195_p3_tasks.txt.gz`; the pass-19 referee checked it by hand: task ids 0..208631,
  171517296 nodes). No per-task raw log of any of the three runs is in the repo (`part3.txt` holds
  only a header and a summary line), and `audit_finite_level.py` reads only the precomputed
  coverage file for this row.
- The audit does not compare node totals with the table, and does not check `mode=` or the
  `--first` restriction. The pass-19 hand check did compare node totals.
- The committed `.exe` files are assumed built from the committed `.rs` sources. Four runs were
  reproduced from fresh builds in pass 19 (§5), and gtile7_p13.exe has the same MD5 as gtile7.exe.
- Reference for item 1: R. Greenfeld, T. Tao, "A counterexample to the periodic tiling
  conjecture", arXiv:2211.15847.

## 7. Discrepancies found in the pass-18 audit (notes vs files)

- Journal pass 7: "159 level-2 controls and 58 level-3 controls are FOUND". `dfs3_controls.txt`
  has **101** level-2 FOUND (61 for p=3, 37 for p=5, 3 for p=13), and `dfs3_controls_L3.txt` has
  58 level-3 FOUND. So 159 is the total over both levels, and every one passes DIRECT3. The claim
  is not affected.
- Before pass 18, gtile7 had **no** positive control at hd = 625, the exact setting of the second
  program for p = 5 level 3. The journal does not claim one, but this is the gap the pass-12 audit
  named. It is closed now (§4).
- The hd = 125 gtile7 controls (n = 50, 100, 145; `composite_B.md` §6) have no raw output file in
  the repo.
- Journal pass 13 and `independent/out/p13/README.md` estimated gtile7 hd = 243 at "about 9 CPU
  hours". The completed run summed to 4.08·10⁵ CPU-s, about 113 h. This affects nothing but the
  estimate.
- Journal pass 5 says Lemmas C/P were checked "exhaustively on all groups of order p², p³ with
  p ∈ {3, 5}". `composite_B.md` §6 shows the exhaustive part covered order p² for p ∈ {3, 5} and
  order 27 only, with order 125 never reached.
- All other quoted counts match the files: tasks, parts, node totals (Z27 1.40e10, Z125 3.39e10,
  Z81 1.65e11, hd625 9.76e11 nodes and 9.97e4 CPU-s, dfs3 2.1e6, 2.0e6, 5.2e6, 2.05e7 and 7.89e6),
  and "no TIMEOUT".

## 8. Review record (pass 19, 2026-11-28)

Two fresh referee subagents, who did not see the journal, reviewed this document: mathematics
(`structure/pass19_review/REFEREE_MATH.md`, 9 findings) and claims/evidence
(`structure/pass19_review/REFEREE_CLAIMS.md`, 10 findings). Neither found anything that blocks the
claim. Every finding was a wording or evidence finding, and all are applied above:
- math F1 and claims F9 (Lemma C is argued in `composite_B.md` §1, not only brute-forced) → §2.2 step 3. Math F2 (divisor-closed) → §1 and
  step 2. F3 (coset wording) → §2.1. F4 (Lemma A gcd) → step 1 note. F5 ("period group") → the §6
  sentence is removed. F6 (label) → step 1. F7 (Horak–Kim) → §6 item 4. F8 (run5.sh) → §5.
  F9 (.exe vs .rs) → §6 residual risks.
- claims F1 (hd = 81 genuine count is 8, not 19) → §4. F2 (missing raw outputs) → §4 gaps.
  F3 and F4 (audit scope, nosym log) → status line and §6. F5 and F6 (reproduction) → §5.
  F7 (determinism) → §5. F8 (labels, Greenfeld–Tao) → §1 and §6. F10 (symcheck ranges) → §3.
