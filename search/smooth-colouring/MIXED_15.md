# No periodic tiling with m_π = 15 at n = 195 (P11, issue #31)

Status: drafted 2026-11-29 (explorer pass 23), completed pass 25, as the document the PR "no
periodic tiling with m_π = 15" is to be reviewed on. **It has not had its /review yet.** The steps
it combines were each read by a referee subagent (passes 6, 12, 19, 21, 22, 24; §2 says which step
where). The combined chain as a whole was read by one referee in pass 25
(`structure/pass25_review/REFEREE_MIXED15.md`, verdict "correct with fixes", F1–F10; F1 applied,
F3, F6, F8, F9 and F10 still pending). The bridging remark BR in §3.1
is new in this document; it was refereed in pass 24 (`structure/pass24_review/REFEREE_BRIDGE.md`,
no blocker).

**Both cases are complete numerically.** The last numerical step, the second program `rsat` for
Σ_R, finished in pass 25: 9435 of 9435 tasks UNSAT, none SAT (§4). So Σ_R, the finite problem of
the cyclic case, is NONE by two independent programs (`rsearch.rs`, `rsat.py`), the standard of
`FINITE_LEVEL.md`, and `audit_mixed15.py` prints ALL CHECKS PASSED (§6).

**This does not settle whether 195 is satisfactory.** It rules out one more family of periodic
colourings. See §7.

## 1. The claim

Notation as in `FINITE_LEVEL.md` §1: T = T_195 ⊂ Z^44, π = {3, 5, 13}, m_π = the π-part of m. For a
period lattice Λ of a periodic tiling T ⊕ L = Z^44 (L + Λ = L, finite index), write
[Z^44 : Λ] = 195·m, and let H(Λ) be the Hall {3,5}-subgroup of Z^44/Λ. If m_π = 15 then
|H(Λ)| = 225, so H(Λ) is one of Z9 × Z25 (cyclic), Z3² × Z25, Z9 × Z5², Z3² × Z5² (non-cyclic).

**Claim (m_π = 15).** No periodic tiling T_195 ⊕ L = Z^44 has a period lattice Λ with m_π = 15.
It is split by H = H(Λ):

- **Part N (H non-cyclic).** No such Λ with H(Λ) non-cyclic.
  Label: [own argument, refereed in passes 21 and 22 (and passes 6, 12, 19 for Lemma A); not
  Lean-checked], using the FINITE_LEVEL level-1 NONEs [numerical: two independent program
  families].
- **Part C (H cyclic, H ≅ Z225).** No such Λ with H(Λ) cyclic.
  Label: the reduction is [own argument, refereed in pass 21 (Theorem D, (J_{2,2,1}) = Σ_R),
  pass 22 (Lemma A step 0) and pass 24 (the bridge BR in §3.1); not Lean-checked; cites
  Łaba–Londner], and the final finite problem Σ_R is **NONE by two independent programs
  (`rsearch.rs`, `rsat.py`)** [numerical: two independent programs, both complete (6831/6831 and
  9435/9435 tasks), both with symmetry breaking, no proof certificate; unreviewed].

Every step is argued for an arbitrary period lattice Λ, not only for Per(L). Together with
FINITE_LEVEL (which excludes, among others, m_π ∈ {1, 3, 5}, the proper divisors of 15), Part N + Part C give: m_π(Per(L)) ≠ 15 for
every periodic tiling, and so the excluded set becomes {1, 3, 9, 27, 81, 5, 25, 125, 13, 15},
which is still divisor-closed.

How it follows (details in §3):
- Lemma A step 0 turns Λ into a factorisation ψ(T) ⊕ B = G with G = H × Z13 of order 2925, ψ a
  surjective homomorphism injective on T, and |B| = 15.
- Part N: dilation D puts B into H × 0; Lemma P (via Lemma D) and §3.2 of pass 20 project the
  tiling onto (a), (b_1^3) in Z9 × Z65 or (b_1^5) in Z25 × Z39, each excluded by FINITE_LEVEL.
- Part C: G ≅ Z2925 is cyclic; Theorem D (Łaba–Londner T2 + standard-complement descent) lands in
  (J_α) with α ∈ {1,2} × {1,2} × {1}; three of these are (a), (b_1^3), (b_1^5), and the fourth,
  (J_{2,2,1}), is exactly the finite system Σ_R.

## 2. Dependencies and their evidence

Labels used:
- [own argument, refereed pass N; not Lean-checked]: one independent referee subagent read the
  argument in pass N and found no blocking error; its wording items were applied. Not a /review of
  this document, not a Lean check.
- [numerical: …]: names the programs. "two independent programs" means programs that share no code.
- [paper: …] quoted verbatim from a source that was read; [secondary: …] a statement read only in a
  later paper that cites the original.

| # | step | where argued | evidence | used by |
|---|---|---|---|---|
| A | Lemma A: periodic tiling with lattice Λ ⇒ ψ(T) ⊕ B = G_π with ψ = k0φ, |B| = m_π (step 0) | `structure/pass2.md` §2; `structure/pass22_review/REFEREE_DILATION.md` §2 step 0 | [own argument, refereed passes 6, 12, 19 (FINITE_LEVEL §2.2 step 1) and 22; not Lean-checked]; uses [paper: Horak–Kim arXiv:1603.00051v1 Thm 8, read], with a finite replacement proof in `pass2.md` | N, C |
| D | Dilation D in finite abelian groups: A ⊕ B = G, gcd(t, |B|) = 1 ⇒ A ⊕ tB = G | `structure/prime_B_reduction.md` §1 | [own argument, refereed passes 6, 12, 19, 22; not Lean-checked]; [secondary: Zhou arXiv:2412.18132v5 Prop. 1 (non-cyclic case attributed to Sands 2000 Prop. 3); Zhao–Yuan arXiv:2002.11872v1 Prop. 2.1; Coven–Meyerowitz math/9802122v1 Lemma 2.2 (Z only)] | N |
| S | The setting: G = H × Z13, B' ⊆ H × 0 (literally), |B'| = 15, fibre form A_k ⊕ B' = H | `structure/pass18_noncyclic/SPEC.md` §1 (with the pass-23 additions); `structure/pass13_mixed.md` header | [own argument, refereed pass 22 (`REFEREE_DILATION.md`, verdict "Correct", no blocker); not Lean-checked] | N |
| LD | Lemma D (d ∈ {15, 45, 75}: Σc = 15, c vanishes at the order-d character ⇒ vanishes at order a or b) | `structure/pass20_noncyclic/README.md` §2 | [own argument, refereed pass 21; not Lean-checked]; [numerical: two independent programs, `structure/pass21_lemmad75/` (CP-SAT M1, enumeration M2), identical solution lists, unreviewed]; cross-reference [paper: Łaba–Londner arXiv:2106.14044v3 Lemma 4.7(i), read via a fetch agent] | N |
| LP | Lemma P: every 15-subset of a non-cyclic H has a non-vanishing triple {λ, μ, λμ} with (ord λ, ord μ) ≠ (9, 25) | pass20_noncyclic §2 | [own argument, refereed pass 21; not Lean-checked] | N |
| R | Projection onto Z_{ord λ} × Z_{ord μ} × Z13 lands exactly on (a), (b_1^3) in Z9 × Z65, (b_1^5) in Z25 × Z39 | pass20_noncyclic §3.2 | [own argument, refereed pass 21; not Lean-checked]; [numerical: `reduce20.py`, own code, 7 witnesses, thin] | N |
| FL | (a), (b_1^3), (b_1^5) have no solution at n = 195 | `FINITE_LEVEL.md` §3 level-1 rows (or its top rows + Theorem 1); (a) also by Theorem 1 or CCP Thm 5.1 | [numerical: two independent program families each; PR #141]; reduction there [own argument, refereed passes 6, 12, 19; not Lean-checked] | N, C |
| T | (T1) and (T2) for A = ψ(T) in a cyclic group with |A| = 195, |B| = 15 | `structure/pass20_descent/README.md` §1, §3 | [paper: Łaba–Londner, Forum Math. Pi, arXiv:2106.14042v3, Thm 1.1 (restating Coven–Meyerowitz, bullet "A tiles ⇒ (T1)") and Cor 6.2, read in full via pdftotext]. Cor 6.2's hypothesis: M = 3²·5²·13, and the only prime beyond the first two, 13, divides |A| = 195 but not |B| = 15 | C |
| TD | L0, L1 (standard complement), L2 (descent step), Theorem D: (J_α) for some α with α_p ≤ v_p(2925), α_13 = 1 | pass20_descent §2–3 | [own argument, refereed pass 21 (`structure/pass21_review/REFEREE_DESCENT.md`, no blocker); not Lean-checked] | C |
| BR | Bridge: Theorem D applied to the reduced tiling of step A (its G is Z^44/ker ψ, cyclic iff H is) | this document §3.1 | [own argument, refereed pass 24 (structure/pass24_review/REFEREE_BRIDGE.md); not Lean-checked] | C |
| PJ | "Pure (J) = (b)": (J_{1,1,1}) = (a), (J_{2,1,1}) = (b_1^3), (J_{1,2,1}) = (b_1^5) | pass20_descent §3 "Properties" and §4 | [own argument, refereed pass 21; not Lean-checked] | C |
| Q | (J_{2,2,1}) ⇔ every fibre A_k is a complement of Q = {0,1,2} × {0..4} in Z9 × Z25 ⇔ every A_k is a C_s- or D_t-translate (Σ_R) | pass20_descent §4; `structure/pass16_R/SPEC.md` §1 | [own argument, refereed pass 21; not Lean-checked] + [numerical: `qcomp.py`, exhaustive exact cover, single script: 1575 complements = 1575 translates]; `audit_mixed15.py` C3 re-derives one inclusion independently | C |
| ΣR-1 | Σ_R has no solution at n = 195 | `structure/pass16_R/README.md` | [numerical: first program `rsearch.rs`, complete: 6831/6831 tasks, NONE; its faithfulness to Σ_R was read by the pass-17 adversarial review (`structure/pass17_review/REVIEW.md`); not a /review] | C |
| ΣR-2 | the same, second program | `structure/pass17_R_sat/README.md` | [numerical: `rsat.py` (pysat, glucose4), written from SPEC only, shares no code with `rsearch.rs`; **complete: 9435/9435 tasks UNSAT, none SAT** (runs 1–5, finished pass 25); unreviewed] | C |

Not used: Theorem 4 (`structure/pass18_thm4/THEOREM4.md`), Sands' goodness results, the (c_{x,y})
searches, the zpat2 `--tilecut` queries, `ncsat.py`. §5 records Theorem 4 as an alternative route.

## 3. The argument

### 3.0 Common start (step A)

Let Λ be a period lattice with m_π = 15, G0 = Z^44/Λ, φ the quotient map. By Lemma A (pass2 §2,
steps 1–4; REFEREE_DILATION §2 step 0) with k0 ≡ 1 mod exp(G0_π), k0 ≡ 0 mod exp(G0_π'),
ψ := k0φ: Z^44 → G := G0_π is a **surjective** homomorphism (k0·G0 = G0_π), injective on T, with
ψ(T) ⊕ B = G, |G| = 195·15 = 3²·5²·13 and |B| = 15. So G = H × Z13 with H = G_3 × G_5 = H(Λ)
(Sylow decomposition; G_13 ≅ Z13). Note: in pass2 this G is called "H"; here H always means the
{3,5}-part.

The new factorisation is the tiling L' = ψ^{-1}(B) with period lattice ker ψ of index 2925
(T ⊕ L' = Z^44: for z ∈ Z^44, ψ(z) = ψ(t) + b with (ψ(t), b) unique, and ψ is injective on T, so t
is unique and z − t ∈ L'; ker ψ has index |G| = 2925 because ψ is onto; ψ(L') = B). It
is not claimed that L itself has this shape; everything below is a necessary condition.

### 3.1 Part C: H cyclic

H ≅ Z9 × Z25 iff G ≅ Z9 × Z25 × Z13 ≅ Z2925 is cyclic.

**Bridge BR [own argument, refereed pass 24 (structure/pass24_review/REFEREE_BRIDGE.md); not Lean-checked].** `pass20_descent/README.md` Theorem D is
stated for "G cyclic, G = Z^44/Λ", for the given period lattice Λ (its line 160). It is applied
here not to Z^44/Λ (which may be non-cyclic even when H is cyclic, e.g. Z^44/Λ ≅ Z2925 × Z2², whose
π'-part Z2² is non-cyclic), but verbatim to the tiling L' of §3.0 and its period lattice ker ψ:
Z^44/ker ψ ≅ G (ψ is surjective), which is cyclic of order 195·15, and the induced factorisation
is ψ(T) ⊕ B = G. Theorem D's m is then the reduced m = |G|/195 = 15, not the m of Λ.

Then (H) of Theorem D holds (m = 15: only 3 and 5 divide m), so (J_α) holds with
α_3 ≤ 2, α_5 ≤ 2, α_13 = 1:
- α = (1,1,1): (a); (2,1,1): (b_1^3) in Z9 × Z65; (1,2,1): (b_1^5) in Z25 × Z39 (step PJ). All
  three are excluded by FINITE_LEVEL §3 (step FL).
- α = (2,2,1): exactly Σ_R (step Q): ψ: primes ≤ 195 → Z9 × Z25 × Z13, injective on [195], every
  Z13-fibre a translate of some C_s or D_t. Σ_R is NONE by `rsearch.rs` (ΣR-1) and by `rsat.py`
  (ΣR-2), two independent programs.

### 3.2 Part N: H non-cyclic

1. **Dilation into H × 0** (step S). By D with t = k, k ≡ 0 (mod 13), k ≡ 1 (mod 225)
   (gcd(k, |B|) = gcd(k, 15) = 1; this is where 13 ∤ m_π is used), ψ(T) ⊕ kB = G with
   kB = π_H(B) × {0}, |kB| = 15. Translate so that 0 ∈ B'. ψ is unchanged. (Pass 13's t = 13 works
   equally.)
2. **Fibre form.** A_k ⊕ B' = H for every k ∈ Z13, |A_k| = 15. So Â_k(χ) = 0 whenever
   B̂'(χ) ≠ 0.
3. **Lemma P** (via Lemma D): since H is non-cyclic, exp H ∈ {15, 45, 75}, and some nontrivial λ ∈ Ĝ_3,
   nontrivial μ ∈ Ĝ_5 have B̂'(λ), B̂'(μ), B̂'(λμ) all ≠ 0. So every A_k vanishes on the Galois classes of λ,
   μ and λμ.
4. **Projection** (step R): π: H → Q = Z_{ord λ} × Z_{ord μ}; with B0 = S_3 × S_5 ⊆ Q, S_p = {0, 1, …, d_p/p − 1} (pass20_noncyclic §3.2),
   π(A_k) ⊕ B0 = Q, and (π × id)∘ψ is a homomorphism Z^44 → Q × Z13, injective on T. By
   (ord λ, ord μ):
   - (3, 5): B0 = {0}, a bijection T → Z195: **(a)**;
   - (9, 5) (only H = Z9 × Z5²): fibres over Z65 are cosets of 3Z9: **(b_1^3) in Z9 × Z65**;
   - (3, 25) (only H = Z3² × Z25): fibres over Z39 are cosets of 5Z25: **(b_1^5) in Z25 × Z39**.
5. These are the objects of FINITE_LEVEL §2.1, all NONE by §3 there (step FL).

## 4. Status of the numerical steps (re-read by `audit_mixed15.py`, §6)

| check | program | result | file(s) |
|---|---|---|---|
| Σ_R, first program | `structure/pass16_R/rsearch.rs`, Aut(G) symmetry on ψ(2), tasks (ψ(2), ψ(3)) | NONE, 6831/6831 tasks, 635 s, 5 threads | `structure/pass16_R/out/n195_R_sym.log` |
| Σ_R, second program | `structure/pass17_R_sat/rsat.py`, pysat (cadical195 in run 1, glucose4 later; the logs do not record the solver), orbit reps for ψ(2) then Stab(ψ(2)) for ψ(3) | **NONE: 9435/9435 UNSAT, 0 SAT**, all 18 ψ(2) groups complete; five resumable runs (task lines 1404 + 218 + 7409 + 264 + 140 = 9435); max task time 11150 s, total task time about 457 000 s | `structure/pass17_R_sat/out/n195_R/task_*.txt` (in `out/n195_R.tar.gz`, read from the archive), `logs/n195_R_run{1..5}.log`, `logs/n195_R_summary.txt` |
| (J_{2,2,1}) = Σ_R | `structure/pass20_descent/qcomp.py` | 1575 complements of Q = 1575 C/D translates, equal | `structure/pass20_descent/qcomp.out` |
| Lemma D, d = 15, 45, 75 | `structure/pass21_lemmad75/m1_cpsat.py`, `m2_enum.py` | 135 / 11 790 / 119 430 solutions, 0 counterexamples, identical lists (hashes agree) | `structure/pass21_lemmad75/*.log`, `sols_*` (d = 75 lists deleted after `cmp`) |
| reduction on witnesses | `structure/pass20_noncyclic/reduce20.py` | 7 valid witnesses reduce as predicted; `bad_w30` rejected | `structure/pass20_noncyclic/reduce20.log` |
| pass-19 classes are triples | `structure/pass20_noncyclic/class_check.py` | 8, 12, 24 triples = orbit sums | `structure/pass20_noncyclic/class_check.log` |
| FINITE_LEVEL rows | gtile / dfs families | all NONE, all complete | see `FINITE_LEVEL.md` §3; `audit_finite_level.py` |

The two Σ_R programs split the search differently (6831 vs 9435 tasks), so their tasks cannot be
compared one by one; agreement is at the level of the final answer only.

**Completion criterion for Part C (met, pass 25):** 9435/9435 checkpoints in
`structure/pass17_R_sat/out/n195_R.tar.gz` (read from the archive by C1), every one UNSAT, and `audit_mixed15.py` C1 PASS.

**A further cross-check, not used by the claim.** (J_{2,2,1}) ⇒ (J_{3,2,1}) by the monotonicity of
(J_α) (pass20_descent §3 "Properties", refereed pass 21), and (J_{3,2,1}) at n = 195 is NONE by
`jdfs` and `jdfs2` (`J_ALPHA.md`). Those programs share no code with `rsearch.rs` or `rsat.py` and
search the group Z27 × Z25 × Z13, so they also exclude Σ_R; but they rely on the C/D fibre argument
of `structure/pass21_jalpha/README.md` §2 [own argument, unreviewed] instead of `qcomp.py`.

## 5. Controls, and an alternative route

Controls (positive = a solution exists and must be found and checked; negative = known NONE):
- `rsat.py`: n = 30 orbit-weighted counts equal the pass-16 counts exactly (329088 all, 256896
  onlyC, 222720 onlyD, 151296 P-cosets, 768 need-CD; and the (3,5,2) ordering); fixed-ψ(2) counts
  equal brute force. 12 witnesses (n = 30 and n = 105, the latter on the same H = Z9 × Z25) pass
  both `check_own.py` and `check_r.py`; `bad_w30` is rejected by both
  (`structure/pass17_R_sat/logs/`).
- `rsearch.rs`: counts against the independent brute force `brute_r.py` on five fixed-ψ(2) cases;
  symmetry counts constant on Aut(G) orbits at n = 30; a genuine-C witness at n = 105; 290 pass-13
  tilings accepted or rejected as predicted (`structure/pass16_R/README.md`).
- The split of `rsat.py` at n = 195: `audit_mixed15.py` recomputes the task list with its own orbit
  code and checks that the orbit-stabiliser weights sum to 2925², i.e. the tasks cover every
  (ψ(2), ψ(3)) up to Aut(G). The split of `rsearch.rs` at n = 195 is not re-checked.
- Lemma D: controls Σc = 8 and Σc = 30 give counterexamples in both programs.
- There is no negative control for Σ_R at n = 195 (no instance with a known NONE that is not the
  instance itself).

**Alternative route for Part C (not used).** Theorem 4 (`structure/pass18_thm4/THEOREM4.md`;
referee `structure/pass19_review/REFEREE_THM4.md`, no fatal error) reduces aperiodic B' in
H = Z9 × Z25 to Σ_R or to a periodic B''. It uses Coven–Meyerowitz Theorem B2 as a black box and
G2 at Z225 [numerical: two independent programs, `structure/pass20_z225/`]. It ends at the same
Σ_R, so it does **not** remove the dependence on ΣR-1/ΣR-2; it only replaces steps T, TD, BR, PJ, Q (and uses S as well).
Its §7 dependency list is partly stale: item 1 calls the dilation "reviewed in earlier passes" (it
was first refereed in pass 22), and item 2 labels the (b_1^p) NONEs "[numerical: single
implementation]" (they have two program families since pass 5).

## 6. Reproduction and audit

```sh
# from search/smooth-colouring/   (audit of everything this document cites; ~75 s)
python audit_mixed15.py            # exit 0 = all PASS, 2 = no FAIL but PENDING, 1 = FAIL

# Sigma_R, second program (resumable; finished tasks are skipped) -- from structure/pass17_R_sat/
python rsat.py 195 3 5 13 --split 2 --procs 4 --solver glucose4 --outdir out/n195_R > logs/n195_R_runN.log 2>&1
python summarize.py out/n195_R 195 3 5 13
# Sigma_R, first program -- from structure/pass16_R/
rustc -O -C target-cpu=native rsearch.rs -o rsearch.exe
./rsearch.exe 195 3 5 13 --threads 5 --log out/n195_R_sym.log          # ~11 min
# (J_221) = Sigma_R -- from structure/pass20_descent/
python qcomp.py > qcomp.out                                              # ~10 s
# Lemma D -- from structure/pass21_lemmad75/ (see its README for the full list)
python m1_cpsat.py 75 15 4 ; python m2_enum.py 75 15                     # ~31 min, ~5 min
# non-cyclic checks -- from structure/pass20_noncyclic/
python reduce20.py ../pass18_noncyclic/wit/*.txt > reduce20.log
python class_check.py > class_check.log
# FINITE_LEVEL rows: FINITE_LEVEL.md §5
```

`../pass18_noncyclic/wit/` is packed in `structure/pass18_noncyclic/cited.tar.gz` (issue #180);
unpack it first, from the repository root: `tar xzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz`.

`audit_mixed15.py` checks (stdlib only):
- C1: every rsat checkpoint parses, ids unique in 0..9434, its (ψ(2), ψ(3)) equals the task list
  recomputed independently, every result UNSAT, no witness file, orbit weights sum to 2925²; and
  (pass 25) every task line of the five run logs is UNSAT with the recomputed (ψ(2), ψ(3)), no id
  is logged twice, and the logged ids are exactly the checkpoint ids. (Complete: 9435/9435.)
- C2: rsearch log header fields, task ids 0..6830 each once, `sols=0` on every line, final line
  `NONE tasks_done=6831/6831 complete=true`.
- C3: `qcomp.out`'s line; recomputes the 1575 distinct C/D translates and checks each is a
  complement of Q (one inclusion; the converse is qcomp's).
- C4: rsat count controls and witness-check log.
- C5: Lemma D log lines (M1 = M2, 0 counterexamples for d = 15, 45, 75; controls have
  counterexamples); the committed d = 15 and 45 lists re-checked line by line with its own
  cyclotomic arithmetic and hash.
- C6, C7: `reduce20.log`, `class_check.log`.
- C8: runs `audit_finite_level.py`, requires `ALL CHECKS PASSED`.
- C9: the Z225 outputs of the alternative route (not needed for the claim).

It does not re-run any solver, does not compare node counts, and reads `lemma_d` d = 75 results
from the logs only.

Output at 2026-11-29 11:35 (pass 25; about 30 s; the C5 line is shortened here):

```
[PASS] C1 rsat Sigma_R (second program): 9435/9435 checkpoints, results {'UNSAT': 9435}, weighted split = 2925^2: True, max task time 11150 s; incomplete psi(2) groups: none; run-log task lines 9435 = checkpoint ids (run1 1404, run2 218, run3 7409, run4 264, run5 140)
[PASS] C2 rsearch Sigma_R (first program): 6831/6831 task ids, nonzero-sols lines 0, final: NONE tasks_done=6831/6831 complete=true nodes
[PASS] C3 (J_221) = Sigma_R identification: qcomp.out says 1575/1575 equal; recomputed: 1575 distinct C/D translates, non-complements 0
[PASS] C4 rsat controls: 13/13 expected count values found, 12 witnesses pass both checkers, bad_w30 rejected: True
[PASS] C5 Lemma D numerics: ... 0 counterexamples, M1=M2 hash True (d = 15, 45, 75); d=15, 45 lists re-checked here
[PASS] C6 reduce20 (Lemma P / reduction on witnesses): 7 valid witnesses checked, bad_w30 rejected: True
[PASS] C7 class_check (pass-19 classes are triples): 8/12/24 triples match orbit sums; 5 classes, all triples: True
[PASS] C8 FINITE_LEVEL rows (via audit_finite_level.py): exit 0, final line 'ALL CHECKS PASSED', level-1 p=3/p=5 lines seen: 4
[PASS] C9 Z225 G2 check (Theorem-4 route only; not used by the claim): 30 cube files UNSAT, CP-SAT s1/s2 INFEASIBLE
FINAL: ALL CHECKS PASSED
```

## 7. What this shows, and what it does not

If the arguments of §3 are right and the searches are correct, it shows:
- Part N: no periodic tiling of Z^44 by T_195 has a period lattice with m_π = 15 and non-cyclic
  {3,5}-part.
- Part C: the same for cyclic {3,5}-part, with Σ_R NONE by two independent programs.

It does **not** show:
1. That 195 is not satisfactory. Non-periodic tilings are untouched, and no periodicity theorem for
   T_195 ⊂ Z^44 is known (Greenfeld–Tao, arXiv:2211.15847, show periodicity fails in general in
   high dimension).
2. Anything for other mixed m_π: 45, 75, 225, … (higher (J_α) in the cyclic case; for non-cyclic H
   Lemma D and Lemma P are stated and checked only for |B'| = 15), or any m_π divisible by 13 together with 3 or 5
   (39, 65, 195, …), where the dilation into H × 0 fails. The (J_α) runs for
   α ∈ {(3,2,1), (2,3,1), (2,1,2), (1,2,2)} at n = 195 (jdfs and jdfs2, every task UNSAT) bear on
   the cyclic cases m_π ∈ {45, 75, 39, 65}; that is a separate claim, stated in `J_ALPHA.md`, and
   not part of this one.
3. Anything Lean-checked.

**Residual risks.**
- Σ_R is the load-bearing finite problem of Part C. Both programs use symmetry breaking (with
  different task splits, so they agree on the final answer only, not task by task), neither emits
  a proof certificate (no DRAT), and `rsat.py` is unreviewed.
- The identification Q rests on one exhaustive script (`qcomp.py`) for the inclusion
  "every complement of Q is a C/D translate".
- FINITE_LEVEL §4 has no unrestricted negative control at p = 5. This matters for (b_1^5), which
  both parts use.
- Lemma P / §3.2 have only thin witness support (7 witnesses, all lifts or n = 30 analogues); the
  argument is short and was refereed, but the numerics do not test it in the n = 195 groups.
- The bridge BR (§3.1) is new; it has one referee (pass 24, `structure/pass24_review/REFEREE_BRIDGE.md`,
  no blocker), not a /review.
- CM / Łaba–Londner: Theorem D uses LL-FMP Cor 6.2 and Thm 1.1 as black boxes (read, hypotheses
  checked by the pass-21 referee).
