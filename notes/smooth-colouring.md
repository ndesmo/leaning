# NOTES: colouring ℤ⁺ with n colours so that a, 2a, …, na are distinct, n = 195

Problem P11 of `PROBLEMS.md`, moonshot issue #31. Slug `smooth-colouring`. Search code and its
README are in `search/smooth-colouring/`.

Labels: [paper: ref, Thm], [preprint: ref, Thm], [numerical: …], [own argument, unreviewed],
[conjecture].

## Statement

n is *satisfactory* if ℤ⁺ can be coloured with n colours so that for every a the numbers
a, 2a, …, na get n different colours. Source: Caicedo–Chartier–Pach, "Coloring the n-smooth
numbers with n colors", EJC 28(1) (2021) #P1.34, arXiv:1902.00446; and MathOverflow 26358.

**Target:** is 195 satisfactory?

### Significance (2026-12-03, #165)

**Why it matters:** to the people who asked (MathOverflow 26358; Caicedo–Chartier–Pach, who
settle every n < 195 by multiplicative colourings) and to Wang–Wang, who leave the least
non-satisfactory n as 195 or 205. Deciding 195 fixes that least n. It also tests whether a
non-multiplicative colouring can ever succeed where every multiplicative one fails, which these papers
leave open at 195. The interest is specialist: one question in a small literature.

**Significant result:** deciding 195, either by an explicit satisfactory colouring or by a proof
that none exists. One route to "none" would be a proof that every satisfactory colouring at 195 is
multiplicative, which with CCP Thm 5.1 shows 195 is not satisfactory [conjecture; not found in the
works listed under Known]. Excluding further m_π classes one at a time (the Frontier in the journal, pass 26)
is not by itself significant; it counts only as a step towards a complete finite-level exclusion,
and only once its reduction and programs are reviewed. The same holds for the lift conjecture for
(J_{2,2,2}) (`structure/pass25_lift/LIFT.md`: every (J_{2,2,2}) solution is a lift of a
lower-level system (S_c)), which would settle the (2,2,2) case only.

**Stop when:** 195 is decided, here or in the literature; or the ranked next units 1–2 (the
m_π = 15 PR and the J_ALPHA PR, pass 26) have landed and the next two attack units on the open
m_π cases or the lift conjecture's Case L yield nothing new.

## Known

- A *multiplicative* colouring is a homomorphism (ℤ⁺, ·) → G, |G| = n, that is injective on
  {1..n}. One gives a satisfactory colouring. CCP find one for every n < 195, and none exists at
  n = 195 [paper: CCP Thm 5.1, reporting FP90 (not read)]. Our exhaustive search agrees [numerical: search/…/multiplicative].
- Forcade–Pollington conjectured that a group G admitting a "group map" injective on {1..k} must be
  abelian. Campbell, arXiv:2610.12087 (8 Oct 2026), claims a proof [preprint, unread beyond the
  abstract].
- **Wang–Wang, arXiv:2609.15081 (14 Sep 2026)** [preprint: Thm 1.1]:
  - χ(B205) = 206, so n = 205 is not satisfactory;
  - χ(B208) = 208, via ℤ104 × ℤ2;
  - 212 ≤ χ(B211) ≤ 213.
  - They state n₀ ∈ {195, 205} and 195 ≤ χ(B195) ≤ 196, so **195 is open in that paper**.
  - Method: reduce an arbitrary tiling to a periodic one, then to a finite computation (Section 4).
- Open check 2026-11-25: one extended web search. It found only CCP, Wang–Wang, Campbell and this
  project's own issue. Nothing resolves 195.
- **Finite-level negative result (this project, PR #141):** no periodic tiling has
  m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}, π = {3, 5, 13}; see `search/smooth-colouring/FINITE_LEVEL.md`.
  [numerical: two independent program families], conditional on the reduction [own argument,
  refereed in passes 6, 12 and 19; not Lean-checked]. It does not settle 195.

## Review

### PR #288, reviewer-loop on 0135ebe (answered 2026-12-03)

1. "[conjecture; nobody has posed or proved it]" claimed more than the searches recorded under
   Known support (BLOCKER): **fixed**, now "[conjecture; not found in the works listed under
   Known]", here and in the body of #31.

### PR #288, reviewer-loop on 9a99925 (answered 2026-12-03)

1. Significant result called the lift conjecture "a satisfactory colouring at 195 forces a
   multiplicative one", which is not the project's lift conjecture (every (J_{2,2,2}) solution is a
   lift of a lower-level (S_c); it settles the (2,2,2) case only) (BLOCKER): **fixed.** The stronger
   statement is now named on its own terms and labelled [conjecture]; the lift conjecture is stated
   correctly as a partial step.
2. "is a special case" of what was unclear (MINOR): **fixed**, now "is not by itself significant;
   it counts only as a step …".

### PR #269, reviewer-loop on b004e18 (answered 2026-12-02)

1. `general/out/SUMMARY.md` Rerun bullet cites FINITE_LEVEL.md for `run_b.sh`, which gives only
   `run.sh` (MINOR): **fixed.** The bullet now says FINITE_LEVEL.md gives `run.sh`, and that
   `run_b.sh` is the same driver with a `SKIP` list (its header comment), from which `driver_b.log` came.

### PR #141, reviewer-loop on a163ef3 (answered pass 21, 2026-11-29)

Patch: `search/smooth-colouring/structure/pass21_pr141/patch_pr141.py`.
1. Ledger lacks the result, SC4 contradicts it: **fixed.** New row SC5 states the claim with its
   labels; SC4 marked superseded by SC5 (m_π = 3 is excluded there).
2. "proved" for own arguments: **fixed.** FINITE_LEVEL §2.2 step 3 and §6 item 4 now say "argued".
3. SC3 vs FINITE_LEVEL: **fixed.** SC3 is relabelled as the early kper search, superseded by SC5.
4. Label definitions: **fixed.** FINITE_LEVEL §1 now defines the label actually used and says the
   pass-19 two-referee review is this document's /review (it followed that protocol).
5. CCP citation: **fixed** to "[paper: CCP Thm 5.1, reporting FP90 (not read)]".
6. Known section: **fixed**, one line pointing to FINITE_LEVEL.md with its label.
7. Audit path: **fixed.** The script now chdirs to its own directory; checked from `/tmp`:
   `ALL CHECKS PASSED`.
8. Step labels: **fixed.** Steps 2–4 now carry the pass 6, 12 and 19 label; the pass-19
   mathematics referee checked them line by line (`pass19_review/REFEREE_MATH.md` items 4–6).
9. p = 5 negative controls: **fixed**, "no unrestricted NONE control at p = 5" in both places.
10. Repository size: **kept, with reason.** The audit reads those raw files, every file is under
   50 MB, and compressing them would change the paths the audit and the document cite. If the
   maintainer prefers archives, that can be a follow-up.

### PR #141, reviewer-loop on d4dc3ff and 183c16d (answered pass 22, 2026-11-29)

1. FINITE_LEVEL §6 item 4 "proves directly": **fixed**, now "argues directly [own argument,
   refereed in passes 6, 12 and 19; not Lean-checked]".
2. FINITE_LEVEL §8 "(Lemma C is proved)": **fixed**, now "(Lemma C is argued in `composite_B.md`
   §1, not only brute-forced)".
3. Pass-21 journal "all nine fixed": **fixed**, it now says finding 2 was only partly fixed then.
4. Scope: **fixed in part, with reason.** The unfinished n = 195 (J_α) checkpoints (6629 files,
   `pass21_jalpha/out/n195_*`) are untracked and ignored until the runs finish. The PR head is the
   journal branch, so the other pass-21 material stays; the PR body now says it is journal material
   for the next result and not part of this claim, and that the audit reads none of it.
5. Local path and classifier note in the pass-21 preamble: **fixed**, reduced to one line.

### PR #141, reviewer-loop on 44093ee (answered pass 23, 2026-11-29)

1. Pass 22 item 4, "about 19 600 tasks": **fixed**, now "19 358 distinct tasks (n = 30: 10 834;
   n = 105: 1 973; n = 195: 6 551)", the count the reviewer derived from `logs/cmp_jsat_*.log`.
2. `pass20_noncyclic/README.md`, dilation step "unreviewed" and "should cite": **fixed** in both
   places. It is now "[own argument, refereed pass 22 (`../pass22_review/REFEREE_DILATION.md`); not
   Lean-checked]" and cites dilation D as SPEC §1 does.
3. Scope: **noted.** The planned mixed m_π = 15 PR will be opened from its own branch.

### PR #204, reviewer-loop on 960ff85 (answered 2026-11-30)

1. MIXED_15.md Part C completion criterion pointed at the untracked `out/n195_R/`: **fixed**, now
   names `structure/pass17_R_sat/out/n195_R.tar.gz` (read from the archive by C1).
2. pass17_R_sat/README.md one-line result ran `summarize.py` on `out/n195_R`: **fixed**, adds
   "(after unpacking `out/n195_R.tar.gz`)".

### PR #231, reviewer-loop on 5efd305 (answered 2026-11-30)

1. PR title and head commit message gave the pre-fix counts (567 files, 22 archives): **fixed** for
   the title, now "Pack 389 more smooth-colouring outputs into 16 archives (#180)". The commit
   message of 5efd305 cannot change without a force-push, which is not allowed; the merge takes the
   corrected PR title.

### PR #255, reviewer-loop on 11dcc19 (answered 2026-12-01)

1. `pass25_j222b/SUMMARY.md`: the kept `out/map195.txt` (now in `structure/pass25_j222b/cited.tar.gz`) has 54 duplicate lines, so a naive count
   gives 123967 tasks, not 123913: **fixed**, the SUMMARY now says so and to use `sort -u` first
   (checked: 123967 lines, 123913 distinct).

## Exploration journal

### 2026-11-25: pass 1 (resumed after an interrupted start)

The interrupted first pass left the multiplicative search, its scan output up to n = 250 and an
unbuilt `periodic/kper.rs`. Its README, which held the "Prop. 3" that kper relies on, was lost.

Strategies this pass:
1. **Literature recheck.** Found Wang–Wang and Campbell (above). The area is now active: Wang–Wang
   came within one case of n₀. An agent read their Section 4 to find why their method does not
   settle 195; see the entry below.
2. **Periodic tilings of index p**, using `kper.rs`, which needed a one-line borrow fix to build.
   - The class tested: φ: ℤ⁺ → ℤ_{np}, p ‖ n, injective on {1..n}, with φ(a) − φ(b) ∉
     qℤ_{np} \ nℤ_{np} for all distinct a, b ≤ n, where q = n/p. Each such φ gives a colouring by
     the tiling φ([n]) ⊕ {0, q, …, (p−1)q}.
   - Sanity: solutions found at n = 12 (p = 3) and n = 30 (p = 5). An independent checker
     (`check_tiling_colouring.py`, written from the definition) accepts them as genuine colourings,
     with blocks checked for x ≤ 2000.
   - Control: n = 205 gives NONE for p = 5 and p = 41. This is consistent with Wang–Wang.
   - **n = 195: NONE for p = 3, 5 and 13.** Each search finished in about 2 s with complete=true
     [numerical: single search, no second implementation yet]. This rules out only the class
     coded; that class is complete for size-p complements only if the lost Prop. 3 is true.
   - Partial recovery of Prop. 3 [own argument, unreviewed]. The dilation theorem gives
     A ⊕ tB = G for t coprime to p. With B = {0, q, …, (p−1)q}, the union of the sets t(B − B) is
     qℤ_N \ nℤ_N. So kper's class is exactly the tilings by this B; that B is general is not
     shown.
3. **Structural reduction (sketch)** [own argument, unreviewed]. Suppose φ: ℤ^k → G is injective
   on S, and A ⊕ B = G with A = φ(S), |G| = 195m and gcd(m, 195) = 1. Tijdeman's dilation theorem,
   in its finite-abelian form, gives mA ⊕ B = G. I recall this as Sands' theorem in Szabó–Sands,
   *Factoring groups into subsets*; the citation is still to be checked.
   - mA lies in mG, a subgroup of order 195.
   - The sum mA + B is direct, so x ↦ mx is injective on A and mA = mG.
   - Then m·φ is a multiplicative colouring at n = 195, which is impossible.
   - **So a periodic tiling must have a period index 195m with gcd(m, 195) > 1.** This is probably
     the content of Wang–Wang Lemma 4.4 ("coprime period extension"); compare when their text is
     read.

4. **Wang–Wang, read in full by an agent** (v1, the only version; the promised ancillary code is
   not on arXiv). Their §7, verbatim: "The missing step at 195 is a reduction of an arbitrary
   tiling by T_195 to a bounded finite search … Neither reduction has been established here for
   195=3·5·13".
   - Their periodicity step (§4.3, "q complete p-gons or p complete q-gons") and the quotient
     bound (Lemma 4.5, two primes only) both need |A| = pq.
   - For three primes, Lam–Leung shows vanishing sums of 195th roots of unity need not be unions
     of polygons, so these steps fail as stated.
   - Consequence: **for 195, a null periodic search proves nothing about non-existence.** Only a
     hit is decisive: a periodic tiling gives a colouring.
   - They also use the Horak–Kim dilation theorem (k·A tiles with the same complement when
     (k, |A|) = 1). It supports the reduction in item 3 to {3,5,13}-groups.
5. **General periodic search, m = 3** (`search/smooth-colouring/general/gtile.rs`, new).
   - The search: φ: ℤ⁺ → G with A = φ([195]) ⊕ B = G and |B| = 3, for G = ℤ_9×ℤ_5×ℤ_13 (cyclic,
     order 585) and G = ℤ_3×ℤ_3×ℤ_5×ℤ_13. It covers every B = {0, b1, b2} up to translation and
     componentwise units: 310 and 466 classes.
   - Pruning: A − A avoids t(B − B) for all t coprime to 3 (`dil=1`, by dilation). The primes in
     (97, 195] are placed by an exact cover of the holes. The symmetry is first-prime orbit-minimal
     under units fixing D0, with every uB tried at the leaf.
   - Bug caught and fixed mid-run: the first version tried only B itself at the leaf, which is
     unsound when uB ≠ B + c. Old outputs are kept in `out/old_unsound_sym/` (in `out/old_unsound_sym.tar.gz`) and are not used.
   - Cross-check: with B = {0, 65, 130} (kper's class) gtile returns NONE after 2.1·10⁹ nodes in
     165 s, independently of kper. This is the second implementation for item 2.
   - Status at the end of this pass (third run, `gtile4`): **310 classes NONE, 4 TIMEOUT
     (10⁹ nodes, about 10 min each), about 462 not reached, no EXISTS.** The processes were then
     stopped.
     - All 310 NONE classes have leaves = 0. No smooth assignment survived, so the leaf-symmetry
       issue above never affected any result.
     - The TIMEOUT classes are progression-type B = {0, x, 2x}:
       - (1,0,0)-steps in ℤ_9×ℤ_5×ℤ_13;
       - in ℤ_3²×ℤ_5×ℤ_13, B = {0, (0,1,0,0), (0,2,1,0)}, {0, (0,1,0,0), (1,2,0,0)} and the
         subgroup {0, (0,1,0,0), (0,2,0,0)}. The subgroup case is the multiplicative case, which
         is known to be NONE.
       - For these B, D0 is small and the pruning is weak. The search needs kper's full stabiliser
         chain instead of first-prime symmetry only.
     - Run history: `out/old_unsound_sym/` (in `out/old_unsound_sym.tar.gz`; run 1, leaf bug) and `out/run2_slowleaf/` (in `out/run2_slowleaf.tar.gz`; run 2,
       uncounted leaf work). Neither run found an EXISTS.
   - Labels: [numerical: single implementation, so far]. A NONE here is not evidence against 195
     (see item 4); only an EXISTS matters. `check_general.py` (independent, from the definition) is
     ready for any hit and passes on n = 12.

Dead ends:
- `periodic/kper_indep.py` (a pure-Python cross-check of kper) is far too slow at n = 195; it did
  not finish n = 205 in about 40 min. gtile replaced it.
- Excluding 195 by bounded periodic searches is ruled out as a proof strategy until a three-prime
  analogue of Wang–Wang §4.3–4.4 exists. Do not spend passes on null searches for that purpose.

Next ideas, ranked:
1. **Finish the m = 3 sweep.** Port kper's stabiliser-chain symmetry and its threading into
   gtile. Skip B that are subgroup cosets (the multiplicative case). Then rerun the TIMEOUT
   classes and the ones not reached.
   - Collect `general/out/m3_*.txt` (the gtile4 outputs `m3_{cyc,nc}_*.txt` are now in `general/out/m3_gtile4.tar.gz`). If the processes died, rerun skipping the B already listed.
   - Speed up generic B: replace the `put` loop over D0 with a bitset OR, or use the full kper
     stabiliser chain. Then rerun the TIMEOUT classes with no limit.
   - Any EXISTS goes to `check_general.py`, then a Lean check by `decide` on the finite tiling.
2. **Existence search with m = 5 and m = 13** (G = ℤ_3×ℤ_25×ℤ_13, ℤ_3×ℤ_5²×ℤ_13, ℤ_3×ℤ_5×ℤ_169,
   and so on).
   - There are too many B to enumerate, so restrict to structured B. Following Wang–Wang (4.8),
     use box or arithmetic-progression B: {0, d, 2d, …} and products.
   - Use local search (simulated annealing on φ) rather than exhaustive DFS. The aim is a hit, not
     a proof of absence.
3. **The structural route to non-existence.** Try a three-prime analogue of the Wang–Wang
   periodicity step, using the Lam–Leung structure of vanishing sums of 195th roots of unity
   (sums of 3-, 5- and 13-gons, with signed combinations) applied to the invariant measure of a
   tiling. This is hard but it is the real gap; brief a subagent with §4.3 of arXiv:2609.15081.
4. Recover "Prop. 3" for kper; this matters less now that gtile covers kper's class directly.

### 2026-11-25: pass 2

Three parallel strategies. No hit, so no PR this pass.

1. **The |B| = 3 periodic case is closed** (`general/gtile5.rs`, `run5.sh`) [own argument,
   unreviewed] + [numerical: single implementation].
   - Reduction: G = H × Z65, with H the 3-Sylow subgroup (Z9 or Z3²). Coprime dilation
     (Tijdeman, with roles swapped: gcd(t, |B|) = 1 ⇒ A ⊕ tB = G) with t = 65 sends B into H.
     There 65 acts as an automorphism. So WLOG B ⊂ H, and A ⊕ B = G iff every H-coset meets A in
     a complement of B in H. Up to Aut(H) and translation, that leaves 5 classes:
     - Z9 {0,1,2}: searched, NONE.
     - Z9 {0,1,3}: no complement in Z9, NONE.
     - Z9 {0,3,6}: a subgroup, so the multiplicative case, NONE by CCP.
     - Z3² non-collinear: searched, NONE. Also by theory: every complement is a coset of
       K = ⟨(1,1)⟩, so A = A + K, and A ⊕ K' = G for another order-3 subgroup K'. That is the
       multiplicative case.
     - Z3² line: a subgroup, NONE.
   - gtile5 does exact fibre pruning over φ = (h, f) with h into H and f into Z65. The primes
     above 97 fill the remaining slots, so every surviving leaf is a genuine tiling.
     - Runs: `sh run5.sh 9 0,1,2 20 50000000000` (20/20 NONE, about 2.6·10⁹ nodes, about 20 s)
       and `sh run5.sh 3,3 0/0,1/0,0/1 16 50000000000` (16/16 NONE). Outputs are in
       `general/out/m3_pass2_gtile5_*.txt`.
     - Validation: gtile5 agrees with gtile4 on existence for n = 3m with m ≤ 27 (except 18), in
       both groups. Its witnesses at n = 21, 39 and 120 pass `check_general.py` (pass −B).
   - This subsumes the 4 TIMEOUT and about 462 unreached classes of pass 1. The files
     `general/out/m3_pass2_{cyc,nc}.txt` (in `general/out/m3_gtile4.tar.gz`) are abandoned gtile4 runs (TIMEOUT at 10⁸); ignore them.
   - **Claim:** no periodic tiling with |G| = 585 exists. As item 4 of pass 1 says, this does not
     bear on non-existence for 195.
   - **Still needed:** a second, independent checker for the Z9 {0,1,2} NONE, and /review of the
     reduction.
2. **Simulated annealing for |B| = 5 and 13** (`local/sa.rs`): a dead end.
   - Best collision counts: 20–25 for |B| = 5, and 261–265 for |B| = 13.
   - Calibration failed: with m = 1 the annealer cannot even find the known lattice colourings at
     n = 190, 196 and 198, where it stalls at 6–10 collisions.
   - **Dead end:** plain annealing is too weak here. Do not retry it without exact completion.
3. **Structural** (`structure/pass2.md`).
   - **Lemma A** [own argument, unreviewed]: T_195 tiles Z^44 periodically iff there is a
     {3,5,13}-group H, |H| = 195m with m > 1, and ψ: Z^44 → H injective on T, with ψ(T) ⊕ B = H.
     The verbatim Horak–Kim Thms 6 and 8 are quoted there.
   - There is no known periodicity theorem for T_195 in Z^44, and Greenfeld–Tao disprove the
     periodic tiling conjecture in high dimension. So the gap is exactly "tiling ⇒ periodic
     tiling".
   - Where Wang–Wang §4.3 breaks for three primes:
     - **O1, counting:** 3a + 5b + 13c = 195 has 109 solutions, only 3 of them pure.
     - **O2:** nonnegative tables that are not sums of polygons.

Next ideas, ranked:
1. **The pure-type question** (structure/pass2.md). Must every completely multiplicative
   χ: [195] → 𝕋 with Σ_{m≤195} χ(m)^k = 0 for all k coprime to 195 have at most one of A_3, A_5,
   A_13 nonzero? This is a finite search over coincidence patterns, which the primes above 97
   constrain strongly.
   - If yes, attempt a three-factor version of Wang–Wang (4.5) and Lemma 4.4.
   - If no, a mixed χ kills the spectral route.
2. **Exact search for |B| ∈ {5, 13} by the pass-2 reduction.** Dilate by t coprime to |B| to push
   B into the p-Sylow part, then run fibre-pruned DFS as in gtile5. Order 975 (Z25 or Z5²) first.
   - Unverified lead: if Sands' good-group classification covers Z975, one factor must be
     periodic, so A is a union of cosets. Check the literature.
3. An independent checker for the gtile5 NONE (Z9 {0,1,2}), then /review of the |B| = 3
   reduction. It is a clean negative result and could become a PR.

### 2026-11-25: pass 3

Two parallel strategies. There are verified findings, but none has passed /review yet, so there is
no PR this pass.

1. **Pure-type question: the answer is no** (`structure/pass3_puretype.md`).
   - The mixed character is χ(p) = e(w_p/195), with the weights in
     `structure/cert_N195_1_2_14.json`.
     - S_k = Σ_{m≤195} χ(m)^k = 0 for all 96 units k mod 195.
     - A_3 = 3, A_5 = 10 and A_13 = 182, so all three are nonzero. The structure is one 3-gon,
       two 5-gons and fourteen 13-gons. Primes in (97,195] fill the small polygons.
   - Checks:
     - [numerical: certificate checked by an independent script]. `puretype_check.py` reduces
       the sums exactly modulo Φ_195 in sympy.
     - A separate 10-line float check written by the main session, sharing no code with the
       search, gives max |S_k| = 4.7e-12.
   - Search: `puretype_search.py 1 2 14` (OR-tools CP-SAT, about 280 s).
   - Consequence: obstruction O1 is realised by an actual character. Condition (ii) plus
     multiplicativity does **not** force A_pA_q = 0. The Wang–Wang §4.3 spectral route can be
     saved only with extra input: (iii), the Frobenius congruences (iv), or positivity of σ_f̃.
     The question is not dead, but the cheap route is.
   - [own argument, unreviewed]: for μ_N-valued χ with N a {3,5,13}-number, the condition reduces
     to S_1 = 0 by Galois conjugation. Non-root-of-unity χ add nothing for mixed examples.
2. **Periodic tilings with |B| = 5 and |B| = 13 are closed** (`general/gtile6.rs`, `run6.sh`,
   `tiles_p2.py`, `out/m5_summary.txt`).
   - Reduction [own argument, unreviewed], as in pass 2: dilating by t = |K| gives B ⊂ H, the
     p-Sylow subgroup of order p². Then, by Rédei's theorem (factors of prime size; cited, not
     re-read), every complement of a non-subgroup B is a coset of an order-p subgroup.
     - H = Z_p²: closed by argument. Every fibre complements the line spanned by a difference in
       B − B, which reduces to the multiplicative case. This holds for p = 5 and 13.
     - H = Z_{p²}: every fibre is a coset of pZ_{p²}. This is one search per p.
   - n = 195 results, all 20/20 splits complete, no limit hit:
     - Z25 × Z39: NONE (3.0·10⁹ nodes).
     - Z169 × Z15: NONE (1.1·10¹⁰ nodes).
     - Z5² classes searched as well: NONE, which is redundant.
     - Labels: [numerical: single implementation]. Ext and coset modes share the search core.
   - Validation:
     - At p = 3, gtile6 agrees with gtile5 for n = 3m, m ≤ 64.
     - At p = 5, three implementations, gtile4 among them, agree that solutions exist for
       n = 5m, m ≤ 29, 5 ∤ m.
     - At p = 13, solutions exist for n = 13m, m ≤ 11.
     - Witnesses pass `check_general.py`.
     - Weakness: no NONE case was validated at p = 5. The planned control at n = 205 and 235 on
       Z5² was stopped.
   - With pass 2, every periodic class with |B| prime is now closed. Composite |B| ≥ 9 remains
     open. As before, this does not bear on non-existence for 195.

Dead ends:
- The spectral route through condition (ii) alone is dead, because the mixed χ above satisfies
  it. Do not retry it without new input from (iii) or (iv), or from positivity.

Next ideas, ranked:
1. **Write up the prime-|B| result** (passes 2 and 3) as a clean negative result:
   - "no periodic tiling with |B| prime";
   - add an independent second checker for the Z9, Z25 and Z169 NONE results;
   - re-read Rédei's statement and the Tijdeman or Horak–Kim dilation statement;
   - then /review and a PR (`Part of #31`).
2. **Test the mixed χ against (iii), (iv) and positivity.** Can a σ_f̃-typical character be
   mixed? If (iv) or positivity excludes every mixed character, the spectral route revives.
3. **Composite |B|**: 9 (Z27, Z9×Z3, Z3³), 15 and 25. Rédei no longer applies. Try a
   Sands/good-group style factorisation argument first, then search.

### 2026-11-26: pass 4

Two parallel strategies. There is no PR this pass: the reduction has not passed /review, and no
second implementation has confirmed the searches.

1. **The prime-|B| reduction, written up rigorously** (`structure/prime_B_reduction.md`)
   [own argument, unreviewed].
   - Claim: suppose a periodic tiling has a period lattice of index 195p with p prime. Then either
     (a) a multiplicative colouring exists, which is excluded by Forcade–Pollington's computation
     as reported in CCP Thm 5.1, or (b) p ∈ {3, 5, 13} and φ: Z^44 → Z_{p²} × Z_{195/p} is
     injective on T with every fibre a coset of pZ_{p²}.
   - The only tool is dilation (D), proved in full in the note by the Frobenius argument in Z[G].
   - The new Lemma 1: if some d ∈ B − B has order p, then A ⊕ ⟨d⟩ = G, which gives (a). It
     disposes of H = Z_p² and of B' − B' ∩ pZ_{p²} ≠ {0} with no search. **Rédei is not needed**,
     and the Z3²/Z5² searches of passes 2 and 3 were redundant.
   - The journal's direction of dilation (dilate B, gcd(t, |B|) = 1) is correct. CCP do not prove
     "no multiplicative colouring at 195" themselves; they report FP90's search.
   - Brute force for p = 3, 5 (`structure/prime_B_bruteforce.py`, `.out`) found no counterexample
     to Lemma 1 or D.
   - The cited statements are now verbatim in §5, from secondary sources: Zhao–Yuan Prop. 2.1
     (Szabó–Sands Thm 7.12), Zhou Prop. 1 and Coven–Meyerowitz Lemma 2.2. Tijdeman's and Sands'
     originals were not read. Łaba–Londner and Tao state weaker versions (t coprime to |G|) and
     must not be cited for D.
2. **Independent second checker for the three (b) NONE results**
   (`search/smooth-colouring/independent/`, CP-SAT): **inconclusive.**
   - The model is correct where it can be tested:
     - exact solution counts match brute force (n = 5, 6, 9, 10);
     - every positive control is solved: n = 3m for m ≤ 27 (including 18), n = 5m for m ≤ 28 with
       5 ∤ m, and n = 13m for m ≤ 11;
     - 61 witnesses pass `direct_check.py` and `check_general.py`.
   - At n = 195, all three cases return UNKNOWN after 1500 s (full model) and after 900 s
     (`--reduce`, primes > n/2 dropped). CP-SAT already times out on the positive control n = 145,
     p = 5, so it is too weak at proving infeasibility here.
   - **Dead end:** CP-SAT as the confirming checker. Do not retry without a much stronger
     formulation.

Next ideas, ranked:
1. **Independent exact DFS** (C or Rust, written from the definition in `prime_B_reduction.md` (b),
   not from gtile5/6). Use a different variable order, e.g. by largest prime first or by fibres,
   plus the `--reduce` completion argument. Validate on the same controls. Then run /review on the
   reduction and open a PR, "no periodic tiling of prime index 195p", `Part of #31`. The PR rests on
   the three searches, D, and FP90 as reported by CCP.
2. Test the mixed character against (iii), (iv) and positivity (pass 3 next idea 2).
3. Composite |B| = 9, 15, 25. Lemma 1 generalises: any d ∈ B − B whose order is coprime to
   |B|/ord(d) … needs thought. Try a Lemma-1-style reduction before any search.

### 2026-11-26: pass 5

Two parallel strategies. Both produced findings, but nothing has passed /review, so there is no
PR this pass.

1. **Independent second checker for case (b): agrees** (`independent/dfs2.rs`)
   [numerical: two independent implementations; dfs2 uses an unreviewed symmetry reduction].
   - Written from `prime_B_reduction.md` §3(b) without reading gtile5/6. It uses a pairwise
     reformulation (φ(r) ∉ F for 8098 difference vectors), forward checking, and the 19 primes
     > 97 left to a bijective completion step. Symmetry breaking is lex-leader under
     U(Z_{p²})×U(Z_K).
   - Validation:
     - exact counts match `brute_count.py` for n = 3, 6, 9 (p = 3) and n = 5, 10 (p = 5);
     - the asc, desc and greedy orders give identical counts at (24,3), (30,5) and (26,13);
     - 107 positive controls found a witness, and all 107 witnesses pass `direct_check.py`.
   - n = 195: COMPLETE-NONE for Z9×Z65, Z25×Z39 and Z169×Z15, about 10⁶ nodes and 15 s each.
     This agrees with gtile5/6.
   - **Gap:** the symmetry breaking was never tested against an exhaustive run on a NONE case. A
     280 s `--nosym` run at p = 13 did not finish.
   - New and unconfirmed: dfs2 says case (b) is NONE for n = 162 and n = 189 with p = 3, even
     though multiplicative colourings exist there. CP-SAT timed out on both. Cross-check these
     with gtile6.
2. **Prime-power |B| reduces to one cyclic search per level** (`structure/composite_B.md`)
   [own argument, unreviewed].
   - Thm 2: suppose the {3,5,13}-part of |B| is p^a. Then (a) holds or (b_a^p) holds, where
     (b_i^p) means ψ: Z^44 → Z_{p^{i+1}}×Z_{195/p}, injective, with every fibre a coset of
     p^iZ_{p^{i+1}}. The proof needs no Rédei and no Lemma 1. Its key step, Lemma C, gives a
     character χ in supp B̂' that kills every fibre's Fourier transform; Lemma V then says
     vanishing p-term sums of p-power roots of unity are μ_p-cosets.
   - Thm 1: the levels are nested, so one NONE at level a excludes every level ≤ a. Lemmas C and P
     were checked exhaustively on all groups of order p², p³ with p ∈ {3, 5}, which covers every
     C ⊕ B = H with |C| = p, about 88k pairs in Z3³ (`composite_bruteforce.out`). No
     counterexample.
   - gtile7 (gtile6 with coset mode extended to Z_{p^{i+1}}; regression identical to gtile6 at
     hd = 9). Positive controls found solutions at hd = 27 and hd = 125, but no hd = 81 controls
     were run. NONE results, all 20/20 splits [numerical: single implementation]:
     - Z27×Z65 (1.4·10¹⁰ nodes);
     - Z125×Z39 (3.4·10¹⁰ nodes);
     - Z81×Z65 (about 1.7·10¹¹ nodes).
   - Consequence, if Thm 2 and these searches hold: there is no periodic tiling whose
     {3,5,13}-part of |B| is 3, 9, 27, 5, 25 or 13. That last case is level 1, from pass 3.

Dead ends:
- Thm 2's argument fails for mixed {3,5,13}-part (for example |B| = 15): the characters χ_q
  map fibres onto unions of μ_q-cosets, and those cosets can repeat, so χ_q is not injective.

Next ideas, ranked:
1. **/review** `composite_B.md` together with `prime_B_reduction.md`. Close the dfs2 symmetry gap
   with a nosym run on a small NONE case (n = 162 if gtile6 confirms it NONE). Then open a PR:
   "no periodic tiling with |B| a prime power p^a, p = 3 with a ≤ 3, p = 5 with a ≤ 2, p = 13
   with a = 1" (`Part of #31`). Before that, run hd = 81 positive controls and dfs2 at level 2.
2. Bound the level through Thm 3 (the lattice M from block differences). If the primes > 97 force
   unimodular directions, a finite set of levels would suffice, and every prime-power |B| would
   be closed.
3. Mixed |B| = 15: a two-character argument (χ_3, χ_5, χ_3χ_5 in supp B̂').
4. The spectral route with (iii), (iv) or positivity (pass 3, idea 2).

### 2026-11-26: pass 6

Two parallel strategies: closing the dfs2 symmetry gap, and an independent adversarial read of the
two reduction notes. There is no PR this pass. The read was a single referee subagent, not the
formal /review, and the fixes it asks for have not been applied yet.

1. **dfs2 symmetry gap: closed for p = 3** (`independent/out/symgap_summary.txt`)
   [numerical: two independent implementations].
   - gtile6 agrees with dfs2 on every new case:
     - NONE for n = 162 and 189 (p = 3), and for n = 176 and 184 (p = 2);
     - EXISTS for n = 156, 159, 165, 186 and 192 (p = 3), and for n = 174 and 178 (p = 2).
     - Outputs are in `general/out/x*_p*.txt` (packed into `general/out/x_gtile6.tar.gz`).
   - Scan with symmetry (`scan_small.sh`): every n ≤ 160 is FOUND for every p ∈ {2,3,5,7,11,13}.
     The only NONE cases up to n = 200 are 162 and 189 (p = 3), 176 and 184 (p = 2), and 195.
   - Exhaustive **no-symmetry** runs are NONE at n = 162 (p = 3, 6.8·10⁷ nodes), n = 176 (p = 2)
     and **n = 195 (p = 3)**.
     - The n = 195 run had 1.7·10⁸ nodes over all 208632 split-2 tasks, in three resumed runs.
       `dfs2_dump.rs` (a copy of dfs2 with `--from`) did the resuming.
     - Coverage was merged from the logs: `out/nosym_n195_p3_coverage.txt`, with per-task node
       counts in `out/nosym_n195_p3_tasks.txt.gz`.
     - So the p = 3 result at 195 does not depend on the symmetry breaking.
   - Exact orbit test (`symcheck.py`) on 17 small FOUND cases with p ∈ {2,3,5,7,13}: all pass.
     - The symmetric solution set is exactly the lex-minimal orbit representatives of the
       no-symmetry set.
     - The orbit sizes sum to the no-symmetry count.
     - The no-symmetry set is closed under the group.
     - Results are in `out/symcheck_small.txt`.
   - Still open: p = 5 and 13 at n = 195 rely on symmetry, which is now supported by the orbit test.
     The no-symmetry run at n = 189 was not done (estimated over 10 min).
2. **Referee read of `prime_B_reduction.md` and `composite_B.md`.** Verdict: both **pass with
   fixes**. There is nothing fatal and no gap that needs a new argument. Tests are in
   `structure/review_pass6/`.
   - Checked correct:
     - D, with the right direction: the dilated set has size coprime to t;
     - Lemma 1 and Q;
     - Steps 1 and 2a–2d;
     - Lemmas V and C, and Thm 1 and Thm 2;
     - removal of the part of |B| coprime to 195 (`pass2.md` Lemma A);
     - coverage: m_π = 1, a prime power, or mixed (the stated gap).
   - Brute force of the abstract Thm 2 claim, with 195 replaced by n = 6 or 10, found no failures
     in 18 groups.
     - Only one coprime-part case was tested (Z30, n = 6), and several planned groups never ran.
     - Negative control: Z36 with n = 6 and m_π = 6 mixed gives 14 failures, so the single-prime
       hypothesis is really needed.
   - Fixes to apply:
     - prime note §0: "m = 1 or composite";
     - state squarefree 195 as a hypothesis in §3;
     - 2b: the fibres are "up to translation";
     - Lemma 1: say why kd ≠ 0;
     - composite note: drop the redundant "(or (a))";
     - state the quantifier via Per(L);
     - Thm 3 Smith form: handle d_r = 0;
     - record the sampled Lemma C/P result.
   - **New observation (referee):** (a) ⇒ (b_i^p), so the NONE results at level ≥ 1 already
     exclude multiplicative colourings at 195. That gives an independent recheck of FP90, though
     from a single implementation per level above 1.

Next ideas, ranked:
1. Apply the referee's fixes. Run hd = 81 positive controls for gtile7. Then run the formal /review
   and open the PR "no periodic tiling with |B| a prime power, levels as in pass 5", `Part of #31`.
   Label it [own argument, reviewed] together with [numerical: two implementations at level 1,
   one at levels 2 and 3].
2. dfs2 at level 2 (Z27×Z65, Z125×Z39), as a second implementation for gtile7.
3. Bound the level via Thm 3 (pass 5, idea 2).
4. Mixed |B| = 15 (pass 5, idea 3).

### 2026-11-27: pass 7

Two parallel strategies: applying the referee's fixes together with the missing gtile7 controls,
and a second independent implementation at levels 2 and 3. Both completed. There is no PR this
pass, because the formal /review has still not been run on the reduction notes.

1. **Referee fixes applied** to `structure/prime_B_reduction.md` and `structure/composite_B.md`.
   Each file now ends with a "Revision (pass 7)" section.
   - All eight fixes from pass 6 are in. None turned out to be wrong when re-derived.
   - Two changes go slightly beyond wording:
     - Thm 3's Smith form now handles d_r = 0: the bound ranges over the nonzero d_r only.
     - The quantifier now goes through m(Λ) = m(Per(L))·[Per(L):Λ].
   - §6 now records the sampled Lemma C/P result: no counterexample on Z81, Z27×Z3, Z9², Z9×Z3²
     and Z3⁴. **The p = 5 groups Z125, Z25×Z5 and Z5³ were never tested.**
2. **hd = 81 positive controls for gtile7** (`general/out/m27_hd81_controls.txt`).
   - gtile7.exe was rebuilt first.
   - Controls: n = 30, 60, 99, 120 and 150 give EXISTS on all 20 splits; n = 180 gives EXISTS on 7
     splits and hit the time limit on the rest.
   - 19 witnesses really use the level-3 residues: their H-values lie outside 27Z81. All 19 pass
     `check_general.py`. A perturbed witness is rejected.
   - **n = 162, p = 3 is NONE at levels 1 and 2 but EXISTS at level 3.**
     - Level 1: two implementations (pass 6).
     - Level 2: gtile7 gives 20/20 NONE, and dfs3 also gives NONE (item 3).
     - Level 3: gtile7 finds a witness, 2.4·10⁹ nodes, which passes `check_general.py` and a
       direct check of its fibres.
     - So the level hierarchy is strict, and a NONE at low levels says nothing about higher
       levels. This makes idea 2 below (bounding the level) essential.
3. **dfs3, an independent search at levels 2 and 3** (`independent/dfs3.rs`). It extends dfs2 with
   `--level i` and shares no code with gtile7 [numerical: two independent implementations; dfs3
   uses symmetry breaking].
   - Validation:
     - At level 1 it reproduces dfs2 exactly, node counts included.
     - Exact counts match `brute_count3.py` on 13 tiny cases at levels 2 and 3.
     - The greedy, asc and desc orders agree.
     - The orbit test (`symcheck3.py`) passes on 18 cases.
     - 159 level-2 controls and 58 level-3 controls are FOUND, and every witness passes
       `direct_check3.py`.
     - The 107 level-1 witnesses, lifted to each higher level, are accepted; perturbed copies are
       rejected.
   - Also found: n = 189 has a level-2 witness, although it is NONE at level 1.
   - n = 195 results, all tasks done, agreeing with gtile7:
     - Z27×Z65: NONE, 2.1·10⁶ nodes;
     - Z125×Z39: NONE, 2.0·10⁶ nodes;
     - Z81×Z65: NONE, 5.2·10⁶ nodes.
     Commands are in `independent/out/dfs3_n195_*.txt`.
   - Gaps:
     - None of the n = 195 runs at levels 2 and 3 was repeated without symmetry breaking.
     - p = 13 has only 3 controls at level 2.
     - Level 3 has controls only for p = 3.
     - Z625×Z39 (p = 5, level 3) was not run.

Dead ends: none new.

Next ideas, ranked:
1. Run the formal **/review** on both reduction notes, then open the PR "no periodic tiling with
   |B| a prime power: p = 3 with a ≤ 3, p = 5 with a ≤ 2, p = 13 with a = 1" (`Part of #31`). The
   searches now have two implementations at every level. Before the PR, if there is time, rerun the
   dfs3 Z27×Z65 case without symmetry (`--nosym`).
2. **Bound the level** via Thm 3, the lattice of block differences. The n = 162 result shows this
   is essential: any full exclusion of prime-power |B| needs a finite bound on the level.
3. Extend the levels: Z243×Z65 and Z625×Z39 with dfs3, and Z13³×Z15 at level 2.
4. Mixed |B| = 15: a two-character argument (pass 5, idea 3).

### 2026-11-27: pass 8

Two parallel strategies: a symmetry-free rerun plus level extensions (computation), and a
structural bound on the level. There is no PR this pass: the formal /review has still not been run
(the budget ran out).

1. **Z27×Z65 (p = 3, level 2) at n = 195 is NONE without the lex-leader symmetry breaking**
   [numerical: dfs3 with `--nosym --first`; 9.09·10⁶ nodes, all 586589 tasks].
   - A pure `--nosym` run was projected at about 3 h, so it was not done.
   - Instead, dfs3 got a new flag, `--first`, which restricts only the first variable (prime 2) to
     orbit representatives of U(Z27)×U(Z65). The representatives come from a separate script,
     `orbit_reps3.py`.
   - This is sound because every group element γ is an automorphism of G that fixes F, so γ∘φ is
     a solution exactly when φ is.
   - Checks:
     - `firstcheck3.py` passes on 9 small cases: the `--first` solution set equals the nosym set
       filtered on its first value, and its orbit closure equals the full nosym set.
     - `symcheck3.py` passes at n = 21, 24, 27 and 30.
   - Commands are in `independent/out/pass8_runs.txt`.
2. **Z625×Z39 (p = 5, level 3) at n = 195: incomplete.** 8994 of 11149 split-2 tasks finished, with
   no solution. To resume, use the command in `pass8_runs.txt`; expect about 6.5 min of setup.
   - The 12 p = 5 level-3 controls are all FOUND, but they are weak: each is a lift of a level-2
     solution.
   - Z243×Z65 (level 4) was not run.
3. **Level bound, structural** (`structure/pass8_level.md`, scripts in `structure/pass8_level/`).
   - Prop. 1 [own argument, unreviewed]: for fixed partition data, the minimal level is the least
     i such that f vanishes on M ∩ p^{i+1}Z^k. So the level is at most log_p exp(Γ_p).
   - **Conjectured sharp bound [conjecture]: level ≤ v_p(n/p).** It reduces to Lemma S:
     exp(Γ_p) ≤ p^{v_p(n/p)} for a downset T and a g whose fibres on T all have size p.
     - At n = 195, v_p(195/p) = 0 for every p | 195. So Lemma S would turn every (b_i^p) into (a),
       and FP90/CCP would then exclude all periodic tilings whose m_π is a single prime power.
   - Evidence [numerical: single implementation]:
     - Every [n] case where level 1 fails but a higher level succeeds needs exactly v_p(n/p):
       162 needs 3, 189 needs 2, 184 needs 2, and 176 needs 3. The n = 176 data (level 2 NONE,
       level 3 FOUND) is new this pass and was predicted before the run.
     - The exhaustive downset brute force in N² and N³ found no violation, and the bound is
       attained.
     - Lemma K, which implies Lemma S, holds in all 165 real witnesses.
   - Where the argument breaks: Lemma 2 rules out only those torsion classes that are differences
     of points of T. An equivalent goal is to show that W = ker ḡ is torsion-free in the tiling
     S ⊕ W = Γ.
   - The downset hypothesis is essential: T = {0, 4}, p = 2 needs level 2.

Dead ends: a pure `--nosym` run at level 2 is too slow for one pass (about 3 h).

Next ideas, ranked:
1. **Test Lemma S directly on T_195.** Search for maps g whose fibres on T_195 all have size p,
   with no f, and compute Γ_p for each. Then try to prove Lemma S for downsets, by induction on
   |T| or by showing W is torsion-free. If it holds, the prime-power |B| family is closed at 195.
2. Run the formal /review on the reduction notes plus Prop. 1, then open the finite-level PR
   (`Part of #31`).
3. Finish Z625×Z39 at level 3 (resume), then Z243×Z65 at level 4.
4. Mixed |B| = 15.

### 2026-11-27: pass 9

Two parallel strategies: testing and proving Lemma S (structural plus computational), and finishing
the level-3 and level-4 runs (computational). There is no PR this pass: /review has still not been
run, and the result below changes the statement under review.

1. **Lemma S and Lemma K are false for general downsets** [numerical: certificate checked by an
   independent script, and by hand]. Notes are in `structure/pass9_lemmaS.md`; the certificate is
   `structure/pass9_lemmaS/cex_downsets.json`.
   - cex1: p = 2, k = 5, T = {0, e5, e4, 2e4, e3, e2, 2e2, e1, e1+e3, 2e1}, g = (1, 2, 4, 3, 3) mod 5.
     - The blocks are {0, e1+e3}, {e1, 2e4}, {e2, 2e1}, {e3, 2e2} and {e4, e5}.
     - So e1 = 2e4, e2 = 4e4 and e3 = −e1 = 8e4, which gives Γ ≅ Z_10 and Γ_2 = Z_2, although 2 ∤ 5.
     - For this (𝒫, g) the minimal level is exactly 1 > v_2(5) = 0: level 0 is NONE and level 1
       is FOUND.
     - T itself still has 32 level-0 bijections through other partitions, so the weaker claim
       "some level works ⇒ level 0 works" is not refuted for this T.
   - cex2 is midpoint-convex, with Γ ≅ Z ⊕ Z_2.
   - **So the pass-8 corollary cannot follow from the downset property alone.** §2 of
     pass8_level.md is amended to say so.
2. **Refined conjecture S′ [conjecture]: Lemma S holds for *shifted* downsets.** A downset is
   shifted if x ∈ T, i < j and x_j > 0 imply x − e_j + e_i ∈ T. T_n is shifted, and neither
   counterexample is shifted under any ordering of the coordinates.
   - Shifted downsets: 0 violations in 220,389 pairs (T, g), with p ∈ {2, 3, 5} and k ≤ 8.
   - Threshold downsets: 0 violations in 429,786 pairs.
   - T_n: exhaustive over all g with fibres of size p, for every n ≤ 42 and every prime p | n with
     p < n, with 0 violations [numerical: single implementation, `lemS.py exh`; cross-checked on
     samples against `check_indep.py`]. The n = 44 run was stopped unfinished.
   - T_195: sampled only. 400 samples for p = 3, 600 for p = 5 and 1000 for p = 13, all with
     Γ_p = 0. The sampling is biased, so this is weak evidence.
3. **Proof attempt** [own argument, unreviewed].
   - Lemma R: a prime that occurs in only one element of T can be dropped without changing the
     torsion of Γ. At n = 195 only the 25 primes ≤ 97 matter.
   - Lemma E: Γ_p = 0 exactly when every edge-additive, block-constant map to F_p lifts to Z.
   - The gap: cex1 is exactly such a map that does not lift. I have not used shiftedness to force a
     lift. Induction on |T| fails because removing points breaks both shiftedness and the equal
     fibres.
4. **Runs at n = 195, all NONE with lex-leader symmetry** [numerical: dfs3, single implementation
   at these levels]. Commands are in `independent/out/pass9_runs.txt`; logs are in
   `independent/out/p9/`.
   - Z625×Z39 (p = 5, level 3): 11149/11149 tasks, 7.89·10⁶ nodes over passes 8 and 9.
   - Z243×Z65 (p = 3, level 4): 22703/22703 tasks, 2.05·10⁷ nodes, 1513 s.
   - Gaps: neither run was repeated with `--nosym`. There are no genuine level-3 controls for p = 5,
     and no level-4 controls at all.

Dead ends: Lemma S for general downsets is refuted by cex1. Midpoint convexity does not rescue it
either (cex2).

Next ideas, ranked:
1. **Prove S′ for T_n**, or at least directly for T_195. Lift edge-additive block-constant maps by
   shifting along e_j → e_i, the move that cex1 lacks. In parallel, search T_195 exhaustively,
   ordering the search by the 25 primes ≤ 97 with block-constant h assigned at the same time.
2. Finish the exhaustive T_n sweep at n = 44 … 60, as a stronger test of S′.
3. Run /review on the reduction notes, with Prop. 1 and §2 as amended, then open the finite-level
   PR (`Part of #31`). It covers p = 3 at levels ≤ 4, p = 5 at levels ≤ 3 and p = 13 at level 1.
4. Add controls at levels 3 and 4, and rerun the level-3 and level-4 cases at n = 195 with
   `--nosym --first`.
5. Mixed |B| = 15.

### 2026-11-27: pass 10

Two parallel strategies: a structural attempt on S′ (shifted downsets), and a faster exhaustive
T_n sweep plus a T_195 search. There is no PR this pass, because the main result is a refutation
of our own conjecture.

1. **S′ is false for T_n itself** [numerical: certificate checked by two independent scripts, plus
   a mod-2 character checkable by hand]. Files are in `structure/pass10_sweep/`.
   - The counterexample is at n = 54, p = 2, m = 27, where S′ predicts Γ_2 = 0:
     g = (3,25,22,13,24,13,9,15,2,5,6,8,10,14,17,21) on the primes 2…53, and Γ has order 54.
     - h = v7+v13+v37+v43 mod 2 is constant on every block (checked by hand), and it has no integer
       lift because rank_Q M = 16.
     - `tiny_check.py cex_T54_p2.json` reports rank_Q 16, rank_F2 15, index 54. I re-ran it this
       pass. `check_indep.py` agrees.
   - In total there are 1936 violators at (54,2), 86 at (58,2), and 16 at (60,2), where exp Γ_2 = 4
     exceeds the bound 2. Both checkers confirm the violation at (60,2), but only check_indep
     computes the exponent there.
   - The sweep used a new Rust tool, `lems.rs`. It reproduces the pass-9 Python histograms exactly,
     and 453 samples match check_indep. Every (n,p) with 44 ≤ n ≤ 58 is complete, as is (60,2).
     (60,3) is partial and resumable; (60,5) was not started.
   - **Every violation so far has p = 2.** No odd p up to n = 60 violates the bound, and odd p is
     the relevant case at n = 195.
   - **Not checked:** whether these g carry an admissible f, which is the only case pass 8's
     Prop. 1 needs. So the *level* bound itself is not refuted.
2. **T_195 is out of reach exhaustively.** Knuth tree-size estimates are 10^25 to 10^29 nodes for
   p = 3, 5 and 13.
   - Random sampling found Γ_p = 0 for 99,952 g at p = 13 and 5,778 g at p = 5.
   - A targeted joint (g,h) search at p = 13 found 1,711 hits, all with Γ_13 = 0.
   - p = 3 was not run.
   - This is weak, biased evidence [numerical: single implementation].
3. **Structural results** (`structure/pass10_shifted.md`) [own argument, unreviewed].
   - Lemma P gives a full presentation of Γ by the partial-additivity relations R on Z_m. So S′ for
     p ∤ m is a lifting statement for R-additive maps Z_m → F_p.
   - Small-m special case: Lemma S holds for every downset when m ≤ 4, and when m ∈ {5,6} with
     p ∉ {2,3} [Lemma P + numerical]. This does not cover m ∈ {15,39,65}.
   - Lemma C, a cyclic-chain criterion, applies to only part of the T_195 samples, and to none of
     them for p = 3.
   - The exhaustive shifted-downset test for small (p,m) found 0 violations. That is consistent
     with item 1, because those m are below 27.

Dead ends:
- S′ (any g, shifted or T_n) as a route to the level bound. It is refuted at (54,2).
- Exhaustive search over g on T_195 is infeasible at about 10^27 nodes.

Next ideas, ranked:
1. **Test the level bound where pass 8 actually needs it:** for the T_54/T_58/T_60 violators, does
   some g carry an admissible f (an actual tiling at level > v_p(n/p))? If none does, restate the
   conjecture with f included (S″). If one does, the level conjecture itself is false at p = 2.
2. Try an odd-p version: is S′ true for odd p? Extend the sweep to (60,3), (60,5) and n ≤ 80 for
   odd p only.
3. Run /review on the reduction notes and open the finite-level PR (`Part of #31`). Its scope is
   unchanged: p = 3 at levels ≤ 4, p = 5 at levels ≤ 3, p = 13 at level 1.
4. Mixed |B| = 15.

### 2026-11-27: pass 11

Two parallel strategies, both computational: test the level bound with f included on the S′
violators, and extend the odd-p S′ sweep. There is no PR this pass.

1. **The per-partition level bound is false at (54,2)** [numerical: certificate checked by an
   independent script; the level-0 obstruction can also be checked by hand]. Files are in
   `search/smooth-colouring/structure/pass11_f/`.
   - All 2038 S′ violators (from `pass10_sweep/ck/exh_{54,58,60}_2.ck`) were tested for an
     admissible f. For p = 2, f is forced: it is 1 on every block difference.

     | (n,p) | bound v_p(n/p) | violators | no admissible f | min level 0 | min level 1 |
     |---|---|---|---|---|---|
     | (54,2) | 0 | 1936 | 1834 | 72 | **30** |
     | (58,2) | 0 | 86 | 86 | 0 | 0 |
     | (60,2) | 1 | 16 | 16 | 0 | 0 |

   - Certificate `cex_level1_T54.json`, on the primes 2..53:
     - g = (3,5,11,23,3,23,22,10,21,4,5,7,12,18,20,24) mod 27;
     - F = (2,0,2,1,0,3,2,2,0,1,2,1,2,0,2,0) mod 4.
     - ψ = (F, g) is injective on T_54 and tiles Z_4×Z_27 with complement {0,1}×{0}.
     - The resulting colouring was checked directly for all a ≤ 20000; I re-ran `verify.py` this
       pass.
   - Level 0 is impossible for this partition. The blocks {1,51}, {5,12}, {27,32}, {30,49} and
     {17,25} have ratio product (51·12·32·49·25)/(1·5·27·30·17) = (56/3)². So the sum of their
     differences lies in 2Z^k, while f would have to give it the odd value 5.
   - **Consequence:** S″ (Lemma S restricted to g that carry an admissible f) is false. Prop. 1
     combined with any exp Γ_p bound cannot prove "level ≤ v_p(n/p)" partition by partition.
   - The **per-n form** still survives at n = 54, since T_54 has level-0 solutions [own argument,
     unreviewed]. The per-n form says that if some level works, then level v_p(n/p) works.
   - The sanity modes reproduce the known minimal levels: 176/2 needs level 3, 184/2 needs 2,
     and 162/3 needs 3.
   - Validation: `verify.py` shares no code with `fcheck.py` or `mkcerts.py`, and it rejected
     all three mutated certificates.
   - Reproduction commands are in `pass11_f/README.md`.
2. **Odd-p S′ sweep: still no odd-p violation** [numerical: single implementation, lems.rs].
   Outputs are in `pass10_sweep/out_pass11/`, with resume commands in `RESUME.txt` (the checkpoints
   of the finished cases are no longer tracked; see `pass10_sweep/SUMMARY.md`).
   - (60,5) is complete: 137,082,380 g, all with Γ_5 = 0.
   - (62,31), (69,23) and (74,37) are complete, with 0 violations.
   - Partial runs, all with 0 violations so far:
     - (60,3): 345/11678 tasks; no progress this pass;
     - (63,7): 321/1343;
     - (65,13): 180/208;
     - (66,11): 279/650;
     - (77,11): 165/524;
     - (78,13): 129/693.
   - Process note: Git-Bash `timeout` does not kill `lems.exe` on Windows. Stop runs with
     `taskkill //F //IM lems.exe`. This is safe, because finished tasks are already in the
     checkpoint.

Dead ends:
- Any partition-by-partition route to the level bound (Prop. 1 plus a Γ_p bound). It is refuted
  at (54,2), level 1 > 0.

Next ideas, ranked:
1. **Test the per-n level conjecture**: look for an n where every solvable partition needs a level
   above v_p(n/p). Start by checking whether the level-1 partitions at n = 54 have a structural
   signature, then run the same test at p = 3. At n = 195, the prime-power-|B| exclusion now rests
   only on the explicit NONE searches.
2. Run /review on the reduction notes and open the finite-level PR (`Part of #31`). Its scope is
   unchanged: p = 3 at levels ≤ 4, p = 5 at levels ≤ 3, p = 13 at level 1. This has been deferred
   since pass 7 and should now take priority over new searches.
3. Resume the odd-p sweep: (60,3), then 63/3, 65/5, 75/3, 75/5 and 81/3.
4. Mixed |B| = 15.

### 2026-11-27: pass 12

Three parallel subagents: a mathematics referee of the reduction notes, an audit of the NONE
claims against the code and logs, and a computational test of the per-n level conjecture. The
first two had not seen the journal. There is no PR this pass: the audit found the two top levels
are single-implementation with no genuine controls (item 2).

1. **Referee of `prime_B_reduction.md`, `composite_B.md` and `pass8_level.md` §1: no error that
   breaks a theorem** [own argument, refereed once by an independent subagent; not yet a full
   two-reviewer /review].
   - Checked and judged correct: the Theorem (reduction), D, Δ, Q and Lemma 1; Lemmas V and C;
     Theorems 1–3, with the Smith-form bound and the Quantifier paragraph; Prop. 1 and Lemma 2.
   - Five wording fixes, all applied (see the "Revision (pass 12)" sections of both notes):
     1. The §0 "equivalent form" was false at m = 1. It now reads m ∉ {1} ∪ {primes}, with m = 1
        excluded only through FP90/CCP.
     2. In the converse "(b_i^p) is a periodic tiling with |B| = p^i", ψ need not be surjective,
        so read it as "some period lattice of index 195·p^i".
     3. D is proved for t ≥ 1. The reduction t ↦ t + N|G| covers t ≤ 0.
     4. The stale "(b_3^3) running" text in composite_B §0 is corrected.
     5. pass8 §1 is retitled "level of a pair (𝒫, f)".
2. **Audit of the n = 195 NONE claims** against dfs2/dfs3/gtile6/gtile7 and every log.
   - Every run completed all its tasks: complete, unique task-id sets, and no TIMEOUT.
   - The code searches exactly the objects the notes define, and the symmetry breaking is sound.
   - Two tiers:

     | Tier | Levels | Evidence |
     |---|---|---|
     | Two independent program families (gtile*, dfs2/dfs3) | p = 3 levels 1–3, p = 5 levels 1–2, p = 13 level 1 | p = 3 levels 1 and 2 also have runs without symmetry breaking |
     | Single program (dfs3 with lex-leader symmetry) | p = 3 level 4 (Z243×Z65), p = 5 level 3 (Z625×Z39) | **no genuine controls at those levels** |

   - By Theorem 1 the levels are monotone, so "levels ≤ 4" rests entirely on the weakest run. The
     PR must state the two tiers separately.
   - dfs3 has never produced a genuine (non-lifted) witness at level ≥ 3. Its n = 162 level-3
     control timed out at 8 s, while gtile7 finds a witness there in 194 s.
   - The p = 5 level-3 controls are lifts of *level-1* solutions (every h ∈ 25Z), not of level-2
     solutions.
   - The p = 13 controls are mostly lifts of level-0 solutions.
   - Stale labels remain: `prime_B_reduction.md:42, 160-161` and `composite_B.md:50, 238` still
     say "single implementation", and `pass8_runs.txt:70` still says Z625 is "NOT settled".
3. **Per-n level conjecture: no counterexample in range** [numerical: dfs3, single
   implementation; every FOUND witness passes direct_check3.py]. Files are in
   `search/smooth-colouring/structure/pass12_pern/` (driver `pern.py`, raw results `phaseA.txt` and
   `phaseB.txt`, commands in `COMMANDS.txt`, 295 witnesses in `w.tar.gz`, which must be unpacked to give `w/`).
   - Numbering: Lk is `dfs3 --level k`, and L0 is the multiplicative case (a). `--level 0` is a
     new use of dfs3 that the controls do not cover. It agrees with CCP at 54, 162 and 205.
   - Every (n,p) with n ≤ 194 was run, 298 pairs:
     - 287 are FOUND at L0;
     - 8 are L0 NONE, L1 FOUND (4/2, 9/3, 16/2, 121/11, 147/7, 156/2, 169/13, 175/5), each with
       min ≤ v;
     - 162/3, 176/2 and 184/2 timed out at 120 s; earlier passes put their minimal levels at v.
   - **Every p ‖ n case below 195 is L0-solvable, so the per-n conjecture has no content there.**
     Its first meaningful test is at n ≥ 195.
   - n = 205 = 5·41:
     - 205/5: NONE at L0 and at L1 (621/621 tasks, 145 s), L2 TIMEOUT;
     - 205/41: NONE at L0, L1 and L2 TIMEOUT.
   - Not run: 212, 214, 217, 218, 220, 235, 242, 244, 246, 247 and 248.

Dead ends: none new. The per-n test below 195 is vacuous for p ‖ n, so it is not worth extending.

Next ideas, ranked:
1. **Close the audit gap, then open the finite-level PR** (`Part of #31`), with its two tiers.
   - Run dfs3 `--level 4` controls (n ≤ 60, with direct_check3), plus symcheck3 and brute counts
     at level 4.
   - Run symcheck3 at p = 5 level 3.
   - Run dfs3 at 162/3 level 3 without a short timeout, to get a genuine level-3 witness.
   - Ideally, run gtile7 hd = 243 and hd = 625 at n = 195 as second programs.
   - Fix the stale labels from item 2.
   - Then run the full two-reviewer /review.
2. **The per-n conjecture at n ≥ 205, where p ‖ n is meaningful.** Run 205/5 and 205/41 at L1
   and L2, then 217 = 7·31, 235 = 5·47 and 247 = 13·19, each with 18 threads and runs of 10
   minutes or more. A counterexample here would warn that 195 could need higher levels.
3. Mixed |B| = 15.

### 2026-11-28: pass 13

Three parallel subagents: controls for the two single-program levels, a per-n level test at
n ≥ 205, and a structural attack on mixed m_π = 15. There is no PR this pass.

1. **Controls at the top levels** (`independent/out/p13/`, README has commands)
   [numerical: dfs3 vs independent brute force].
   - dfs3 now finds a strict level-3 witness at n = 162, p = 3: FOUND in 5.6 s, level 2 NONE.
     direct_check3 accepts it. The new `liftcheck3.py` shows it is a strong non-lift
     (elements of order 81).
   - Forced non-lift controls (`--nosym --first U`, with h(2) a unit):
     - p = 3 level 4: 16 witnesses for 12 ≤ n ≤ 60, all strong non-lifts.
     - p = 5 level 3: witnesses at n = 25, 40, 45.
     - All pass direct_check3.
   - The full counts and the h(2)-unit restricted counts from dfs3 match a new brute force,
     `brute_count3b.py` (all primes, no symmetry). The restricted zeros serve as negative
     controls.
   - symcheck3 passes at p = 3 level 4 (n ≤ 21) and at p = 5 level 3 (n ≤ 30).
   - **The tiers are unchanged:** both n = 195 NONEs at the top levels still rest on one
     program. The controls are at n ≤ 60.
   - The second program has started: gtile7 hd = 243 (p = 3, level 4) at n = 195. 24 of 400
     parts are done, all NONE (1.27·10¹¹ nodes), and the whole run needs about 9 CPU hours. It
     was stopped at the end of the pass; resume it from `independent/` with
     `sh ../general/out/g7_n195_hd243/run.sh 4 400`. gtile7 controls at n = 12, 30 and 60 give
     genuine level-4 witnesses.
   - The stale labels from pass 12 are fixed in `prime_B_reduction.md`, `composite_B.md` and
     `pass8_runs.txt`.
2. **Per-n level test at n ≥ 205** (`structure/pass13_pern/`) [numerical: dfs3 only].
   - L1 is NONE at 205/41, 217/7, 217/31, 235/5, 235/47, 247/13, 247/19, 214/2, 218/2 and
     220/5. L2 is NONE at 205/5.
   - There is no counterexample, and no FOUND result to check.
   - 205/41 L2 hangs in dfs3's symmetry setup (2.5 GB, no tasks started after 28 min). Try
     `--nosym` next time.
   - Unfinished L1 runs (212/53, 214/107, 218/109, 220/11) have resume commands in the
     README.
   - The colouring checker `colour_check.py` was validated on old witnesses and rejects a
     perturbed one.
3. **Mixed m_π = 15** (`structure/pass13_mixed.md`) [own argument, unreviewed].
   - Prop. 1: if B′ is periodic, quotienting reduces the tiling to cases already excluded.
     The exact gap is now **B′ aperiodic with ≥ 2 primes of π in m_π**.
   - Prop. 2: an explicit aperiodic B′ in Z9×Z25 has complements that no homomorphism
     handles. So no Theorem-2-style argument (homomorphisms of G only) can close the mixed
     case.
   - New family (c_{x,y}): ψ into Z_{3^x}×Z_{5^y}×Z13, with fibres that are cosets of the
     order-15 subgroup.
     - Theorem 3′ gives its finite form.
     - (c_{x,1}) ⇒ (b^3) and (c_{1,y}) ⇒ (b^5).
     - [conjecture] Mixed implies some (c_{x,y}). It holds in all 162 n = 30 tilings tested,
       including 36 that are genuinely mixed [numerical: tilings verified by two scripts; the
       partition test was single implementation].

Dead ends: none new. (Prop. 2 kills the homomorphism-only route for the mixed case.)

Next ideas, ranked:
1. Resume gtile7 hd = 243 at n = 195. When it finishes, run gtile7 hd = 625 (p = 5, level 3).
   Then run /review and open the finite-level PR with the two tiers.
2. Implement the (c_{2,2}) search on Z9×Z25×Z13, with controls at n = 30 and n = 105.
3. L2 per-n runs at 217, 235 and 247, and 205/41 with `--nosym`.

### 2026-11-28: pass 14

The gtile7 hd = 243 run was resumed, plus two parallel subagents: an exact (c_{2,2}) search
and a structural attack on the mixed m_π = 15 gap. There is no PR this pass.

1. **gtile7 hd = 243 (p = 3, level 4) at n = 195, the second program for the top p = 3 level.**
   - The pass-13 driver was still running with 4 workers. I replaced it with `run_b.sh` at 14
     workers, skipping the 4 parts still running under the old driver.
   - **206 of 400 parts are done, all NONE.**
   - The driver is still running detached. Resume it from `independent/` with
     `sh ../general/out/g7_n195_hd243/run.sh 16 400`; it skips finished parts. Do this only
     after checking with `tasklist` that no gtile7_p13.exe is running, or the parts will
     collide.
2. **(c_{x,y}) exact search** (`structure/pass14_c22/`, README has commands).
   - Label: [numerical: single program c22.rs, run with and without Aut(G) symmetry breaking;
     count controls against an independent brute force `brute_c.py` agree in 11 cases at
     n ≤ 30; positive controls checked by the independent `check_colouring.py`].
   - (c_{2,2}) on Z9×Z25×Z13 at n = 195 is **NONE**: 3583/3583 tasks with symmetry breaking and
     176088/176088 without, no timeout.
   - (c_{3,2}) and (c_{2,3}) are NONE as well, with symmetry breaking only, all tasks complete.
   - Consistency: (c_{1,1}), (c_{2,1}) and (c_{1,2}) are NONE, which agrees with CCP and the
     (b_1) NONEs.
   - Genuine (2,2) witnesses exist at n = 30 and 42. At n = 105 there is none: only lifts
     exist, and genuine (2,2) is NONE there.
   - [own argument, unreviewed] (c_{2,2}) is not implied by the excluded (b) levels, so this
     NONE is a new exclusion.
3. **Mixed gap, structural** (`structure/pass14_struct/NOTE.md`) [own argument, unreviewed].
   - Theorem 4 covers cyclic H = Z9×Z25 with B′ aperiodic. At least one of three outcomes holds (pass 17 review: they overlap):
     (i) a periodic replacement B″ exists, which reduces to the closed prime cases;
     (ii) every fibre is a coset of P, which is (c_{2,2}) and is now excluded numerically;
     (iii) a residual case R, where S_{B′} = {3, 5} and the fibres are C_s/D_t shapes, the
     Prop-2 families.
   - It uses Coven–Meyerowitz B1/B2, read in the source. It also uses Sands 1957 "good groups"
     for Z225 and Z75, an **[unverified citation]** taken from memory.
   - It was checked exhaustively on the Z36 analogue (`cyclic_classify.py`, `replace_check.py`).
   - Prop 6 reduces the pure-C_s part of R to a finite test over F_3, which has not been run.
   - The non-cyclic H (Z3²×Z25, Z9×Z5², Z3²×Z5²) are untouched, and they are not good groups.

Dead ends: Lemma 2 replacement provably cannot give a periodic B″ in the pure-C_s part of R
(Prop 5).

Next ideas, ranked:
1. Finish gtile7 hd = 243, then hd = 625. Then run /review and open the finite-level PR with the
   two tiers.
2. Run the Prop-6 F_3 test on pass-13 samples and search R directly. Verify Sands 1957 from the
   source, or replace it via CM Lemma 2.4.
3. A second program for (c_{2,2}) at 195, for example a CP-SAT model in ortools. Then push to
   (c_{3,3}) and (c_{4,2}).

### 2026-11-28: pass 15

Two subagents ran this pass. The gtile7 hd = 243 driver from pass 14 kept running with 14
workers. There is no PR.

1. **gtile7 hd = 243 (p = 3, level 4) at n = 195.**
   - **240 of 400 parts are done, all NONE** (1.56e12 nodes, 62k CPU-seconds).
   - The driver is still running detached. Resume it as in pass 14 only if `tasklist` shows no
     gtile7_p13.exe.
2. **Sands citation check** (`structure/pass15_sands/CITATION.md`) [cited, secondary sources only].
   - Four arXiv surveys and papers plus MathWorld, with verbatim quotes, agree on three facts:
     - Z225 and Z75 are good (every factorisation has a periodic factor).
     - Z3²×Z25, Z9×Z5² and Z3²×Z5² are not good.
     - The sense of "good" matches its use in NOTE §3.
   - Correction: the completed classification is Sands 1962 (Acta Math. Acad. Sci. Hungar. 13,
     153–169), not 1957 alone. I fixed this in pass14 NOTE.md.
   - I did not read a primary source (paywalled).
3. **Prop-6 F_3 test** (`structure/pass15_prop6/`, README has commands) [numerical on the n = 30
   analogue; own argument, unreviewed].
   - **Dead end as an exclusion route.** Prop 6 is a test on one *given* tiling, and no tiling
     exists at 195 to feed it. It cannot exclude the pure-C_s part of R without either a proof
     for every hypothetical R-tiling or an exhaustive search restricted to R.
   - **NOTE's "iff" is too strong.** Its criterion 3v ∉ R + 3M_3 (= condition L) is strictly
     stronger than Prop 6's hypothesis F. L fixes the sign of f_3 = ±φ_3/3 per row: 44 of 500
     synthetic instances satisfy F but not L. With rows of 2, L and F coincide.
   - **n = 30 analogue (H = Z4×Z9):**
     - 230 pass-13 tilings and 200 new tilings were checked, the new ones verified by pass-13
       `verify.py`.
     - Every tiling is pure-C, as Theorem 4 predicts.
     - L and F hold in every non-trivial one.
   - This is weak evidence: the tilings are random-restart samples, and many have shifts on
     free primes, where L holds trivially.

Dead ends: Prop 6 as a standalone exclusion of R (reason above).

Next ideas, ranked:
1. Finish gtile7 hd = 243, then hd = 625. Then run /review and open the finite-level PR.
2. Do a coset-mode exact search restricted to R at 195, in the style of c22.rs: S_{B′} = {3,5},
   Φ45 ∤ B′, C_s/D_t fibres. Alternatively, prove F for all R-tilings using the per-row sign
   freedom.
3. A second program for (c_{2,2}) (CP-SAT), then (c_{3,3}) and (c_{4,2}).

### 2026-11-28: pass 16

The gtile7 hd = 243 run finished. I started the hd = 625 run detached and ran two parallel
subagents. There is no PR yet.

1. **gtile7 hd = 243 (p = 3, level 4) at n = 195 is complete: 400/400 parts NONE.**
   - Label: [numerical: second program, agreeing with the dfs3 NONE of pass 9].
   - The top p = 3 level therefore rests on two programs.
2. **gtile7 hd = 625 (p = 5, level 3) at n = 195** (`general/out/g7_n195_hd625/`).
   - One part takes about 370 s. The driver runs detached with 14 workers.
   - At the end of the pass **249 of 400 parts were done, all NONE.**
   - To resume, first check with `tasklist` that no gtile7_p13.exe is running. Then run
     `sh run.sh 14 400` in that directory from a login bash (`bash -lc`); it skips finished
     parts.
3. **Exact search restricted to case R** (`structure/pass16_R/`, with SPEC.md and a README of
   commands).
   - **The finite system** [own argument, unreviewed]. Find ψ into Z9×Z25×Z13, injective on
     [195], such that every Z13-fibre projects to a translate of a C_s or a D_t shape.
     - The grid Q = {0,1,2}×{0..4} is a common complement, so every solution is a genuine
       tiling.
     - The conditions on B′ only select shapes, so the union covers pure-C, pure-D, doubly
       mixed, and Theorem 4(ii).
   - **Result:** rsearch.rs gives **NONE at n = 195, 6831/6831 tasks** (Aut(G) symmetry
     breaking, 635 s).
     - Label: [numerical: single program].
     - A `--nosym` cross-check is partial: 1433/841272 tasks, all NONE. It needs about 50 h;
       the resume command is in the README.
   - **Controls:**
     - At n = 30, exact counts satisfy inclusion–exclusion, and the only-P counts equal c22's.
     - Five fixed-ψ(2) counts agree with the independent `brute_r.py`.
     - Counts are invariant on Aut(G) orbits.
     - Of the 290 pass-13 tilings, 260 are accepted by both the checker and the search. The
       30 rejects are all from the case-(ii) seed.
     - Witnesses pass the independent `check_r.py`, and a perturbed witness is rejected.
     - There is a genuine-C R witness at n = 105 on the same H, so R is not empty in general.
   - **Consequence** [own argument, unreviewed]. Combined with Theorem 4, no periodic tiling
     has m_π = 15 with cyclic H = Z9×Z25. Theorem 4 itself is unreviewed, and it cites Sands
     from secondary sources only.
   - Naming note: in NOTE.md's convention, pass 15's "all pure-C" at n = 30 was probably
     D-type for seed 1.
   - `tmp/` holds regenerable scratch files and is not committed.
4. **Second program for (c_{2,2}): CP-SAT** (`structure/pass16_cpsat_c/`, README has proofs and
   commands).
   - The model is validated:
     - Seven count controls match `brute_c.py`.
     - Witnesses at n = 30, 42 and 105 pass two checkers.
     - Genuine (2,2) at n = 105 is INFEASIBLE in all 18 splits, agreeing with c22.
   - **At n = 195 it is inconclusive:**
     - 5 of the 18 ψ(2) splits are INFEASIBLE, all in presolve.
     - 4 splits are UNKNOWN at 360 s, with very few conflicts.
     - 9 splits were not run.

Dead ends: the integer/AllDifferent CP-SAT model for (c_{2,2}), as formulated, will not close
195 within a reasonable budget.

Next ideas, ranked:
1. Finish hd = 625, then run /review and open the finite-level PR with both tiers. The PR should
   also report the R-search NONE, labelled as resting on the unreviewed Theorem 4.
2. Get a second program for R and (c_{2,2}): a boolean SAT encoding with one-hot fibre-position
   slots, or continue the rsearch `--nosym` run.
3. /review Theorem 4 (pass14_struct/NOTE.md) together with the R SPEC.
4. The non-cyclic H (Z3²×Z25, Z9×Z5², Z3²×Z5²) for mixed m_π = 15.

### 2026-11-28: pass 17

The gtile7 hd = 625 run finished. Two parallel subagents ran: an independent SAT second program
for case R, and an independent adversarial review of Theorem 4 and the R SPEC. There is no PR
this pass; the finite-level PR is now unblocked (see next ideas).

1. **gtile7 hd = 625 (p = 5, level 3) at n = 195 is complete: 400/400 parts NONE.**
   - 9.8e11 nodes, about 99.7k CPU-seconds. The parts at multiples of 25 are the heavy ones,
     taking up to 4432 s each.
   - Label: [numerical: second program, agreeing with the dfs3 NONE].
   - **Both top levels now rest on two programs.** These are p = 3 level 4 (hd = 243, pass 16) and
     p = 5 level 3 (hd = 625). This closes the tier-2 gap that the pass-12 audit flagged.
2. **SAT second program for case R** (`structure/pass17_R_sat/`, README has the encoding, the
   symmetry proof and commands).
   - `rsat.py` is written from SPEC.md and solved with pysat. The author did not read
     rsearch.rs, brute_r.py or symcheck.py.
   - Symmetry breaking uses Aut(G)-orbit representatives for ψ(2), then for ψ(3) under the
     stabiliser of ψ(2), giving 9435 tasks.
   - Controls:
     - Every n = 30 count matches pass 16. The count with no symmetry breaking is 329088, and
       the orbit-weighted split reproduces it.
     - n = 105 is SAT, including a genuine-C witness.
     - All 12 witnesses pass check_r.py and the new check_own.py, and a perturbed witness is
       rejected by both.
   - **n = 195: 1622 of 9435 tasks done, all UNSAT.** This is partial agreement with the
     rsearch NONE, not yet confirmation. Hard tasks take 30–1030 s, and glucose4 is about 4×
     faster than cadical195 on them.
   - **The run is still going, detached, with 14 processes** (started at the end of this pass,
     log `logs/n195_R_run3.log`). To resume, first check `tasklist` for python processes running
     rsat.py, then run from `pass17_R_sat/`:
     `python rsat.py 195 3 5 13 --split 2 --procs 14 --solver glucose4 --outdir out/n195_R`.
     Finished tasks are skipped. Summarise with `python summarize.py out/n195_R 195 3 5 13`.
3. **Independent review of Theorem 4 and SPEC** (`structure/pass17_review/REVIEW.md`, plus an
   independent Z4×Z9 check in `indep_z36.py` and `indep_z36.out`).
   - Label: [own argument, one independent subagent review; not the full two-reviewer /review].
   - It found **no fatal error and no loss of generality** in SPEC. The case split is
     exhaustive, and CM B1/B2 are used within their hypotheses. The reviewer re-read CM from the
     arXiv PDF and quotes it verbatim.
   - Fixable gap: Sands is still cited only from secondary sources, and the symmetric case
     S_{B′} = {9,5} also needs Z45 to be good. The reviewer sketches a replacement, CM Lemma 2.4
     plus Lemma 3 recursing through Z75, Z45, Z25, Z15 and Z9, which removes Sands. It was checked
     by hand only.
   - Minor fixes:
     - The partition {3,9,5,25} needs CM Lemma 2.1(2), not B1.
     - "Exactly one outcome" should read "at least one". I fixed this in the pass-14 entry.
     - The outcome labels clash with the case labels in NOTE §3.
     - SPEC §5 should list the full dependency chain: pass-13 Prop 1, the m_π = 3 and 5
       closures, the (b_1) NONEs and CCP/FP90.
   - The R search already includes outcome (ii), so the c22 CP-SAT result is not needed for
     this case.

Dead ends: none new. On hard R tasks, cadical195 and kissat are slower than glucose4, and an
extra fibre-size cardinality constraint did not help.

Next ideas, ranked:
1. **Open the finite-level PR** (`Part of #31`). Both tiers now have two programs at every level.
   - First fix the stale labels listed in pass 12, item 2.
   - Then run the full two-reviewer /review on the reduction notes and the finite-level summary.
2. Let the rsat run finish, which needs roughly a day. Then the R NONE rests on two programs.
3. Apply the review fixes to pass14 NOTE.md and SPEC §5, and write out the Sands-free proof
   from finding 5. Then run a full /review of Theorem 4.
4. The non-cyclic H (Z3²×Z25, Z9×Z5², Z3²×Z5²) for mixed m_π = 15.

### 2026-11-28: pass 18

Three parallel subagents worked on the finite-level PR document, a Sands-free rewrite of
Theorem 4, and the non-cyclic H. There is no PR this pass: /review is the next step.

1. **The rsat second program for case R is still running: 6841 of 9435 tasks done, all
   UNSAT.** Thirteen of the 18 ψ(2) groups are complete. The five groups (3,0,1), (3,1,0),
   (3,1,1), (3,5,0) and (3,5,1) remain. The resume command is in the pass-17 entry.
2. **`search/smooth-colouring/FINITE_LEVEL.md`** is the self-contained finite-level claim for
   the PR: the exact statement, the reduction chain with the label of each step, a table of 19
   runs, the controls and their gaps, reproduction commands, and what the result does and does
   not prove.
   - `audit_finite_level.py` re-derives every completeness claim from the raw output files and
     prints `ALL CHECKS PASSED`.
   - **New controls for gtile7 at hd = 625:** 52 of 80 split runs found witnesses at n = 25,
     40, 45 and 50. All 52 pass direct_check3, and 36 of them are genuine (not lifts) by
     liftcheck3. Before this, the hd = 625 setting had no positive control.
   - The stale labels are annotated "updated pass 18".
   - **Discrepancies found:**
     - the hd = 125 controls quoted in composite_B §6 have no raw output file in the repo;
     - Lemma C/P were never tested on a group of order 125, which corrects the pass-5 claim;
     - pass 7's "159 level-2 controls" is the total over levels 2 and 3;
     - the dfs2 `--nosym` p = 3 run keeps only a merged coverage file and the last raw log.
   - Weak points for the reviewers:
     - the reduction notes have never had a formal two-reviewer /review;
     - there are no negative controls at p = 5 or p = 13;
     - every top-level run uses symmetry breaking.
3. **Theorem 4 rewritten without Sands** (`structure/pass18_thm4/THEOREM4.md`)
   [own argument, unreviewed].
   - It uses CM Lemma 2.1, Lemma 2.4 and Theorem B2 (quoted verbatim from arXiv math/9802122)
     and the elementary lemmas E0–E7. Prop G1 covers Z_{pq²} (Z75, Z45) and Prop G2 covers
     Z_{p²q²} (Z225). The cases {3,25} and {9,5} are both written out. All the pass-17 review
     fixes are applied, and §7 gives replacement text for SPEC §5.
   - **Small-group facts** [numerical: brute force]: `python -u small_groups.py 8` prints ALL
     CHECKS PASSED. It covers every factorization of Z9, Z15, Z25, Z45 and Z75 that has an
     aperiodic small factor, up to 578,125 per case, with 0 violations. A negative self-test
     shows the predicates can fail.
   - **Gaps:**
     - Z225 has no direct check; it rests on G2 reducing to G1.
     - CM Lemma 2.4 and Theorem B2 are used as black boxes.
     - Some quotes had symbols restored after pdftotext dropped them.
4. **Non-cyclic H** (`structure/pass18_noncyclic/`, with SPEC.md and README.md)
   [own argument, unreviewed].
   - Theorem 4 and Σ_R do not carry over to non-cyclic H. The right finite system is the
     general Σ_H: ψ on the primes ≤ 195 into H×Z13, plus a set B′ ⊆ H of size 15, with ψ([195])
     ⊕ (B′×0) = G. It also covers cyclic H without using Theorem 4.
   - `ncsat.py` agrees with the independent `brute_nc.py` on 11 counts. Witnesses at n = 30 and
     n = 105 (lifted to all four H) pass `check_nc.py`.
   - **The encoding is too weak.** Even at n = 105 it does not find the known solution in
     300 s with only ψ(2) and ψ(3) fixed.
   - At n = 195 on Z3²×Z5²: 48 tasks UNSAT (all trivial), 34 UNKNOWN, none SAT, out of 720.
     The detached run may still be going (parent PID 39760); stop it with
     `taskkill /PID 39760 /T`, because it is unlikely to settle anything.

Dead ends: the plain SAT encoding of Σ_H, with B′ free, at n = 195.

Next ideas, ranked:
1. Run the full two-reviewer /review on FINITE_LEVEL.md, then open the finite-level PR
   (`Part of #31`).
2. Run /review on THEOREM4.md, with gaps 1 and 2 stated up front.
3. Let rsat finish (2594 tasks remain), then record that the R NONE rests on two programs.
4. Non-cyclic H: enumerate the size-15 tiles B′ of each H up to Aut and translation, then solve
   one fixed-B′ instance per class, which is fast.

### 2026-11-28: pass 19

Pass 19 was first interrupted after its preflight, and this entry covers the rerun. Four parallel
subagents ran: two fresh referees of FINITE_LEVEL.md, one referee of THEOREM4.md, and a non-cyclic H
attack. The finite-level PR is opened this pass.

1. **Formal two-reviewer review of `FINITE_LEVEL.md`** (`structure/pass19_review/REFEREE_MATH.md`
   and `REFEREE_CLAIMS.md`). Neither referee saw this journal.
   - **No finding blocks the claim.** There are 9 math findings and 10 claims findings, all wording
     or evidence. All are applied, by `structure/pass19_review/patch_finite_level.py`, and recorded
     in FINITE_LEVEL §8.
   - The most substantive correction: the hd = 81 controls have **8** genuine witnesses, not 19.
   - Several §4 controls have no raw output in the repo (hd = 27, the gtile4/5/6 agreement, and
     the p = 5 and p = 13 L1 gtile controls).
   - The claims referee checked all 19 rows of the §3 table by hand. It also rebuilt gtile7 and
     dfs2 from source and reproduced four node counts exactly.
   - The math referee checked the reduction chain, the encodings and the symmetry breaking, and
     found them sound.
2. **Referee of THEOREM4.md** (`structure/pass19_review/REFEREE_THM4.md`).
   - **No fatal error.** The three declared gaps are the only substantive ones.
   - CM Lemma 2.4's proof was checked against the paper, so gap 2 now covers only Theorem B2.
   - Five wording findings (W1–W5) are **not yet applied**.
   - **Gap 1 (Z225) is still open.** There is an independent SAT checker in `pass19_review/z225/` (partly packed in `pass19_review/outputs.tar.gz`)
     (`goodcheck.py`, with self-tests in `selftest.py`). Its negative control finds a bad Z72
     factorization, and Z36 is UNSAT. Four single-core Z225 runs, s1 and s2 with and without sym,
     all timed out after 1816–2401 s with no answer.
3. **rsat second program for R: 8944 of 9435 tasks done, all UNSAT.** The only group left is
   ψ(2) = (3,5,1), at 94 of 585. The run is still going; the resume command is in pass 17.
4. **Non-cyclic H** (`structure/pass19_noncyclic_B/README.md`) [own argument, unreviewed].
   - Enumerating B′ directly is hopeless, at about 15^14 classes.
   - New ingredient: **decoupling by zero set (Lemma 2).** B′ matters only through Z(B′), so it is
     enough to take the inclusion-maximal realizable zero patterns up to Aut(H). `zpat2.py`
     enumerates them. It matches the independent `brute_pat.py` on 6 small cases, and
     `count_ctl.py` reproduces the pass-18 brute_nc counts.
   - **Quotient reduction (`reduce.py`).** Every pattern class found reduces to a periodic tiling
     of a *cyclic* group:
     - Z3²×Z25 → Z195 and Z975 (|B0| = 1, 5);
     - Z9×Z5² → Z585 and Z195 (3, 1);
     - Z3²×Z5² → Z195 (1).
   - The reduction was checked on the real n = 105 witnesses.
   - **Not complete:** the "no more classes" `--tilecut` queries were still running at the end of
     the pass (commands in the README). The ψ CP-SAT solver failed its n = 105 positive control.
     That solver is a dead end like ncsat, but it is no longer needed if the reduction closes.

Dead ends:
- Enumerating size-15 tiles B′ of non-cyclic H directly, because there are too many classes.
- The CP-SAT ψ-solver with B′ fixed at n = 105 (UNKNOWN after 300 s).

Next ideas, ranked:
1. Answer review comments on the finite-level PR.
2. Finish the zpat2 `--tilecut` completeness runs. Then check that the cyclic exclusions cover
   Z195 with |B0| = 1, Z585 with |B0| = 3 and Z975 with |B0| = 5. If they do, the non-cyclic mixed
   m_π = 15 case closes, conditional on reviewing Lemma 2 and the quotient lemma. Try the same
   reduction for cyclic H.
3. Let rsat finish its last group, then record that the R NONE rests on two programs.
4. Z225 gap: cube-and-conquer by residue-count vectors, or enumerate C up to units and then solve
   the exact cover. Apply THEOREM4 W1–W5.

### 2026-11-28: pass 20

Three parallel subagents worked on the non-cyclic m_π = 15 case, the Z225 gap in Theorem 4, and a
general descent for mixed m_π. There is no new PR this pass. PR #141 (finite level) is still
waiting for review and has no comments yet.

1. **Non-cyclic m_π = 15 is closed, conditionally** (`structure/pass20_noncyclic/README.md`)
   [own argument, unreviewed].
   - **Lemma D (arithmetic).** Take d ∈ {15, 45, 75} and c ≥ 0 on Z_d with Σc = 15. If c vanishes
     at the order-d character, it vanishes at the order-a or the order-b character.
   - **Lemma P.** Every 15-subset B′ of a non-cyclic H has a non-vanishing triple {λ, μ, λμ}. So
     the maximal zero patterns are exactly the complements of these triples: 8, 12 and 24. This
     matches the pass-19 classes and orbit sums, so **the pass-19 class lists are complete** and
     the stuck `--tilecut` queries are redundant.
   - The projection onto Z_{ord λ}×Z_{ord μ} lands exactly on three excluded cases: (a), (b_1^3) in
     Z9×Z65, and (b_1^5) in Z25×Z39. No mismatch with FINITE_LEVEL §2–3 was found.
   - Checks:
     - `reduce20.py` passes on all pass-18 witnesses and rejects `bad_w30`;
     - `class_check.py` agrees with the pass-19 classes;
     - CP-SAT confirms Lemma D at d = 15 and d = 45. **d = 75 has no numerical check** (UNKNOWN).
   - Pass-19 Lemma 2 and the quotient lemma were re-checked and judged correct.
   - The argument rests on the pass-13 setting, B′ ⊆ H × 0, and on the FINITE_LEVEL NONEs.
2. **Z225 gap (Theorem 4 gap 1) is closed computationally** (`structure/pass20_z225/README.md`)
   [numerical: two independent programs; Lemma M is own argument, unreviewed].
   - The statement needed is (G2-225): Z225 has no factorization A ⊕ C with |A| = |C| = 15 and both
     factors aperiodic.
   - **Lemma M:** A ⊕ C = Z_N implies uA ⊕ C = Z_N for every unit u. This gives the Sands-type
     divisor test (T) and made the search fast.
   - Program 1, pysat with 30 cubes up to AGL symmetry, is UNSAT. Program 2, CP-SAT with no cubes,
     is INFEASIBLE: s1 in 583 s and s2 in 290 s.
   - Controls: Z72 SAT, Z36 UNSAT, and Z225 SAT once either aperiodicity is dropped.
   - There are no DRAT proofs, because drat-trim is not installed.
   - THEOREM4.md now has the referee's W1–W5 applied, in "Revision (pass 20)".
3. **General descent** (`structure/pass20_descent/README.md`). Everything here is [own argument,
   unreviewed], except the Łaba–Londner statements, which are [paper: Łaba–Londner, Forum Math Pi
   (arXiv:2106.14042) Cor 6.2; Invent. Math. (arXiv:2106.14044) Thm 1.2, quoted verbatim].
   - For **cyclic** G with at most two of 3, 5, 13 dividing m, T2 holds, and every tiling descends
     to a finite problem (J_α): Φ_s | A for the seven s built from the α_p.
   - **(J_{2,2,1}) is exactly the Σ_R of rsat.** `qcomp.py` finds 1575 complements of Q, which equal
     the C_s/D_t translates. So a complete rsat UNSAT closes cyclic m_π = 15 **without Theorem 4
     or Sands**. This is a second, independent route.
   - **Refuted:** "every tiling descends to a smaller m". Genuine level-4 controls (m = 81, cyclic)
     admit no descent. The level problem remains the real obstacle.
   - Not covered: cyclic G with 3·5·13 | m and some exponent ≥ 2, all non-cyclic G with other m,
     and the higher (J_α).
4. **rsat second program for R: 9031 of 9435 tasks done, all UNSAT.** Only ψ(2) = (3,5,1) is left,
   at 180 of 585. The run is still going; the resume command is in the pass-17 entry.

Housekeeping:
- The pass-18 ncsat run (PID 39760) and the three zpat2 `--tilecut` runs are still alive. Stopping
  them was not possible from the agent session, so they need a manual `taskkill`. Both are now
  redundant (item 1).
- The descent subagent left a scratch copy of a Forum Pi PDF in `C:/w/tmp_ll`, outside the repo. It
  can be deleted.

Dead ends: none new. Literature does not give an independent "Z_{p²q²} good" statement in
periodic form; CM and Łaba–Londner state Sands only in containment form.

Next ideas, ranked:
1. Answer review comments on PR #141 when they arrive.
2. Let rsat finish. Then cyclic m_π = 15 closes by two routes (Theorem 4 and the T2/(J_{2,2,1})
   route). After that, run /review on pass20_noncyclic (Lemmas D and P) and on pass20_descent's
   Theorem D, and open a "mixed m_π = 15" PR (`Part of #31`).
3. Write a (J_α) solver (seven Φ_s linear conditions) and run it on (3,2,1), (2,3,1), (2,1,2) and
   (1,2,2), with controls at n = 30 and n = 105. This would extend the exclusions to m_π = 45, 75,
   39 and 65 in cyclic G.
4. Get a numerical check of Lemma D at d = 75, by splitting into cubes over residue vectors.

### 2026-11-29: pass 21

Preflight found stray non-explorer files in the worktree; none were committed. The rsat run 3 had
died writing a checkpoint and was restarted as run 4.

1. **PR #141 reviewer-loop findings answered** (d4dc3ff): eight fixed in full, finding 2 only in part
   (one "proves" left; closed in pass 22), repo size kept with a reason. Details in the Review section above.
2. **Referee of pass20_descent** (`structure/pass21_review/REFEREE_DESCENT.md`): **no blocking
   findings.** Theorem D holds, Łaba–Londner statements checked against arXiv HTML and their
   hypotheses met, (J_{2,2,1}) = Σ_R both ways, rsat.py read in full and judged a correct encoding.
   FIX items (not yet applied): the m_π = 195 bullet claims only descent, not closure; the
   dependency list for closing m_π = 15 must also name FINITE_LEVEL's level-1 rows, "Pure (J) = (b)",
   qcomp and (T1); `lift_9_25` is cyclic, so 6 of 7 witnesses are non-cyclic.
3. **Referee of pass20_noncyclic** (`structure/pass21_review/REFEREE_NONCYCLIC.md`): **no blocking
   findings.** Lemma D (all three d), Lemma P and the §3.2 projection checked. FIX items (not yet
   applied): add the referee's own d = 75 cube check, give the Galois/CRT reasons in §3.2 step 1,
   reconcile with pass13_mixed.md §3 (no contradiction: its counterexamples live in the excluded
   cyclic (p², q²) case), state the exact theorem (period lattice with m_π = 15 and non-cyclic
   {3,5}-Sylow); the dilation into H × 0 should cite Tijdeman/Sands, and is the one inherited step
   no referee has reviewed.
4. **Lemma D at d = 75 checked numerically** (`structure/pass21_lemmad75/`) [numerical: two
   independent programs, CP-SAT with 4011 cubes and a solver-free enumeration, identical solution
   lists]: 119 430 solutions at d = 75, none vanishing at both the order-a and order-b characters.
   d = 15 and 45 re-checked; negative controls (s = 8, s = 30, one alternative dropped) all fail as
   they should. A third, cruder CP-SAT check by the referee also agrees.
5. **(J_α) solver** (`structure/pass21_jalpha/`): `jsat.py` (rsat widened), `check_j.py`,
   `brute_j.py`. Counts match brute force on 19 small instances; 8 positive controls SAT and
   checked. At n = 195 **nothing decided**: (3,2,1), (2,3,1), (2,1,2), (1,2,2) reached 0.2–15% of
   tasks, all finished ones UNSAT. Too slow; resume commands in its README.
6. **rsat: 9219 of 9435 tasks, all UNSAT**; ψ(2) = (3,5,1) at 369/585. Run 4 is still going
   (`logs/n195_R_run4.log`).

Dead ends:
- SAT (glucose) on (J_α) at n = 195 for α beyond (2,2,1): minutes per task, days to weeks total.

Next ideas, ranked:
1. Let rsat finish; then apply the two referees' FIX items and open the "mixed m_π = 15" PR
   (`Part of #31`): cyclic via Theorem D + rsat (and Theorem 4), non-cyclic via Lemmas D, P.
   Get the Tijdeman/Sands dilation step into H × 0 reviewed first.
2. A dfs3-style DFS for (J_α) using the C/D fibre rule (pass21_jalpha README §2), validated
   against brute_j.py and jsat.py on small cases, then run on the four α.
3. Answer any new review on PR #141.

### 2026-11-29: pass 22

1. **PR #141 reviews on d4dc3ff and 183c16d answered** (93647b8); see the Review section. The
   unfinished n = 195 (J_α) checkpoints are no longer committed (`pass21_jalpha/.gitignore`). The
   PR body now says that the pass-20/21 material on the branch is not part of its claim.
2. **The pass-21 referees' FIX items are applied** to `pass20_descent/README.md` and
   `pass20_noncyclic/README.md`: 16 items, with responses at the end of both files in
   `pass21_review/`. Labels are now "[own argument, refereed pass 21; not Lean-checked]".
   - The m_π = 195 bullet now claims only descent.
   - The dependency list for closing m_π = 15 is complete.
   - Six of the seven witnesses are non-cyclic.
   - The exact non-cyclic theorem is stated.
   - `pass13_mixed.md` §3 "Consequence" now says its obstruction is specific to cyclic H with
     both Sylow subgroups non-elementary.
3. **Referee of the dilation into H × 0** (`structure/pass22_review/REFEREE_DILATION.md`): **correct,
   no blocker** [own argument, refereed pass 22; not Lean-checked].
   - B′ ⊆ H × 0 holds literally, using dilation D with gcd(k, 15) = 1. This needs 13 ∤ m_π.
   - D's proof in `prime_B_reduction.md` §1 holds in every finite abelian group.
   - Small analogues were checked exhaustively (one program): 100 288 tests of D with no failure,
     and dilations by t with gcd(t, |B|) > 1 broke the tiling in every test.
   - **Fix applied:** SPEC §1 had cited "Horak–Kim with the factors swapped", which is wrong. It
     now cites D, with the secondary sources Zhou Prop. 1 and Zhao–Yuan Prop. 2.1.
   - MINOR items 2–6 are not yet applied: label D's citations in `prime_B_reduction.md` as
     secondary, notation of H, the choice of dilation (t = 13 or k), and "gives L′".
   - With this, **every step of the non-cyclic m_π = 15 argument has been refereed.**
4. **jdfs, a direct Rust DFS for (J_α)** (`structure/pass22_jdfs/`) [numerical: jdfs, validated,
   unreviewed].
   - It agrees exactly with brute force on 22 count instances, and with jsat task by task on 19 358
     distinct tasks (n = 30: 10 834; n = 105: 1 973; n = 195: 6 551).
   - All 8 positive controls are SAT and pass `check_j.py`.
   - The negative control (1,1,1) at n = 195 is completely UNSAT (525 tasks, 1.3 s).
   - It is about 10²–10⁴ times faster per task than jsat.
   - n = 195 at the end of the pass, all done tasks UNSAT and none SAT. Nothing is decided yet:
     - (3,2,1): 2409/29415;
     - (2,3,1): 7917/47685;
     - (2,1,2): 4108/23443;
     - (1,2,2): 2779/36445.
   - The runs are detached and resumable (README §5). Their checkpoints are not committed until
     the runs finish.
5. **rsat: 9287 of 9435 tasks, all UNSAT.** Run 4 is at 256/404 and still going.

Dead ends: none new.

Next ideas, ranked:
1. When rsat reaches 9435/9435, open the "mixed m_π = 15" PR (`Part of #31`). Cyclic: Theorem D +
   rsat, and Theorem 4. Non-cyclic: Lemmas D and P + the dilation. Before that, apply
   REFEREE_DILATION's MINOR items and run /review on the combined document.
2. Let jdfs finish the four α, then rerun the timed-out tasks with `--tlimit 0`. Get a second,
   independent check on the hard tasks (jsat with a long time limit, or a fresh checker). A complete
   UNSAT would extend the exclusion to m_π = 45, 75, 39 and 65 in cyclic G.
3. Use jdfs to try (2,2,2) and the α with 3·5·13 | m. That is the start of the level problem.

### 2026-11-29: pass 23

Preflight: the worktree held stray non-explorer changes (skills, docs, tools and other notes, a
newer state than origin/main). They are parked unpushed on the local branch
`backup/explorer-stray-2026-11-29` so nothing is lost; only this problem's logs were committed here.

1. **PR #141 review on 44093ee answered** (344e1d3): task count 19 358, and the dilation label in
   `pass20_noncyclic/README.md`. See the Review section.
2. **jdfs first sweep at n = 195 is complete** for all four α [numerical: jdfs, validated,
   unreviewed]. Every task id is present in `out/n195_<α>/ck.txt`, with **0 SAT**:
   - (3,2,1): 29 401 UNSAT, 14 TIMEOUT of 29 415;
   - (2,3,1): 47 664 UNSAT, 21 TIMEOUT of 47 685;
   - (2,1,2): 23 433 UNSAT, 10 TIMEOUT of 23 443;
   - (1,2,2): 36 439 UNSAT, 6 TIMEOUT of 36 445.
   - The 51 TIMEOUT tasks are rerunning with `--tlimit 0` (run4, detached). Nothing is decided until
     they finish, and a complete UNSAT still needs a second program on the hard tasks.
3. **jcnf, an independent CNF checker for (J_α)** (`structure/pass23_jcheck/`) [numerical:
   independent checker, unreviewed]. It encodes the tiling form (L1) directly, without the C/D fibre
   rule, solved with CaDiCaL via pysat.
   - Validation: 20 brute-force counts match; all 10 834 n = 30 split-2 tasks agree with jdfs,
     including 322 SAT whose witnesses pass `check_j.py`; two n = 105 positive tasks SAT, checked.
   - n = 195: 251 jdfs-UNSAT tasks agree, 0 disagreements, **but all 251 are root-refuted by jdfs
     (nodes = 0)**. jcnf decided no hard task and no TIMEOUT task in 20+ minutes each.
   - Its runs on the (2,1,2) and (1,2,2) TIMEOUT lists continue detached (resumable).
4. **Draft `search/smooth-colouring/MIXED_15.md` + `audit_mixed15.py`** for the mixed m_π = 15
   result. The audit has no FAIL; C1 (rsat, the second program) is PENDING at 9295/9435. REFEREE_DILATION's
   MINOR items 2–6 are applied (`prime_B_reduction.md`, SPEC §1, `pass13_mixed.md`, responses in
   REFEREE_DILATION.md). Inconsistencies found while drafting:
   - **Coverage gap:** Theorem D is stated for G = Z^44/Λ cyclic, and the non-cyclic case splits on
     H. Neither covers H cyclic with a non-cyclic π′-part (e.g. Z2925 × Z2²). The bridge "BR" (apply
     Theorem D to ψ⁻¹(B), whose quotient is G_π) closes it in MIXED_15 §3.1 [own argument,
     unreviewed]; it needs a referee.
   - The cyclic case is already NONE by rsearch (6831/6831); rsat makes it two programs. The
     descent README and pass-20 journal say rsat "closes" it, which is the wrong way round.
   - Stale statuses: `pass20_descent/README.md:217`, `pass17_R_sat/README.md:7`, `THEOREM4.md:3,
     492, 497`, `SPEC.md:3`. Not yet fixed.
5. **rsat:** run 5 (4 procs) is going, 9295/9435 UNSAT, all done tasks UNSAT.

Dead ends:
- Plain CDCL on the tiling CNF (3–10 M clauses) is too slow for the hard n = 195 (J_α) tasks on
  this machine. It cannot be the second program there.

Next ideas, ranked:
1. Referee bridge BR, fix the stale statuses, and when rsat completes, run /review on MIXED_15 and
   open its PR from its own branch (Part N could go first on its own).
2. Collect jdfs run4 on the 51 TIMEOUT tasks. For a second program on hard tasks, write an
   independent DFS (a different branching order, from the definition), not CDCL.
3. (2,2,2) and α with 3·5·13 | m via jdfs.

### 2026-11-29: pass 24

Preflight: last pass's logs committed (e4ff572). The two jcnf runs on the TIMEOUT lists (a recorded
dead end) are still running; killing them was refused by the permission classifier, so they were
left alone.

1. **jdfs finished (J_α) at n = 195 for all four α, with every task UNSAT and 0 SAT**
   [numerical: jdfs, validated, unreviewed; one program]. The tracked checkpoints are
   `structure/pass22_jdfs/out/n195_<α>/ck.txt` (2bec6a0). The run4 reruns with `--tlimit 0`
   decided every TIMEOUT task UNSAT. Counts: (3,2,1) 29 415, (2,3,1) 47 685, (2,1,2) 23 443,
   (1,2,2) 36 445.
   - "51 TIMEOUT" in pass 23 counted the TIMEOUT tasks left after the sweep. jdfs2's author counts
     67 distinct (ψ2, ψ3) pairs with *some* TIMEOUT line (15/30/11/11). Both counts are consistent,
     since some tasks timed out in run 1 and were decided in a later run. To reconcile exactly.
   - With a second program this would exclude m_π = 45, 75, 39 and 65 in cyclic G.
2. **jdfs2, a second (J_α) solver** (`structure/pass24_jdfs2/`) [numerical: jdfs2, validated,
   unreviewed].
   - It was written from pass20 §3 and pass21 §2 without reading jdfs.rs. It works in coordinates,
     tests box-disjointness plus the explicit C/D shapes, uses a fixed prime order (`--order`) and
     computes its own orbit split.
   - Validation: 22/22 brute-force counts match. Against jdfs, task by task: 10 834 tasks at n = 30
     and 66 020 at n = 105, 0 disagreements. All 790 SAT witnesses pass check_j. The (1,1,1)
     control at 195 is UNSAT, agreeing on all 525 tasks. Its orbit split at 195 is identical to
     jdfs's.
   - **Caveat:** in the default increasing order its node counts equal jdfs's, or are exactly 1
     higher, on every n = 105 task. So it independently implements the same search tree, not a
     different one. With `--order 13,11,7,5` the tree really is different: about 10× more nodes
     at n = 30, with the same answers.
   - n = 195 at hand-off: all 300 hardest (3,2,1) tasks were UNSAT and agreed; (2,3,1) was at 96/300.
     The runs are detached and resumable: `run195.sh 8` (hard lists, then full sweeps) and
     `run195_order.sh 2` (reversed order on the TIMEOUT tasks). The PIDs are in `logs/pids.txt`.
3. **Referee of bridge BR** (`structure/pass24_review/REFEREE_BRIDGE.md`): **correct, no BLOCKER
   and no FIX, four MINOR findings** [own argument, refereed pass 24; not Lean-checked].
   - Theorem D applies word for word to (L′ = ψ⁻¹(B), ker ψ) with the reduced m = 15.
   - "Cyclic iff H is" holds. The case split over the four H covers every period group with
     m_π = 15, so the pass-23 coverage gap is closed.
   - Small-analogue check: n = 6, G0 = Z12 × Z5², 200/200 pass.
   - MINOR items 1–2 are applied in MIXED_15.
   - Not yet applied:
     - item 3, `pass20_descent` lines 160–162 are narrower than what MIXED_15 now uses (true, but
       narrower);
     - item 4, `pass20_noncyclic` line 19, "H is well defined" is false in general (9Z×Z vs 3Z×3Z).
       Nothing depends on it, since the argument is per Λ, but the sentence must be fixed.
   - The stale statuses are fixed in `pass20_descent/README.md`, `pass17_R_sat/README.md`,
     `pass18_thm4/THEOREM4.md` and `pass18_noncyclic/SPEC.md`. Check whether `pass16_R/SPEC.md:3`
     was the one meant.
4. **(J_{2,2,2}) (m_π = 195), first attack** (`structure/pass24_j222/`) [own argument,
   unreviewed; numerical: j3dfs, validated, unreviewed].
   - It is the tiling ψ(T) ⊕ [0,3)×[0,5)×[0,13) = Z9 × Z25 × Z169.
   - The C/D fibre reduction fails here, and no coset-shape theorem holds. There are explicit
     "mixed" brick tilings that are aligned in no coordinate. So any exclusion must use the
     multiplicative structure.
   - Lift lemma: solutions that are ≡ 0 mod p_c in one coordinate are lifts of a lower level, and
     at 195 those levels are all NONE. Empirically every (2,2,2) solution at n = 30 is a lift, and
     n = 105 had 40 872/40 885 tasks done with 0 genuine. [conjecture] Every (2,2,2) solution is a
     lift.
   - j3dfs (jdfs generalised, with an exact-cover leaf for the large primes) passes 22 counts and
     the n = 30 per-task brute force; the n = 30/105 witnesses pass `check_j3.py`.
   - **n = 195: 86 962 / 123 913 tasks done, all UNSAT, 0 SAT, 46 TIMEOUT**. The run continues
     detached (PIDs in `logs/pids.txt`, in `structure/pass24_j222/cited.tar.gz`), with a chained no-limit retry of the timeouts.
5. **rsat: 9420 / 9435, all UNSAT** (run 5 still going).

Dead ends:
- jdfs2 in its default order is not a "different search", because it reproduces jdfs's tree node
  for node. Only a different branching order counts as a different search.
- C/D-style shape classification for (2,2,2) is ruled out by the mixed tilings.

Next ideas, ranked:
1. When rsat reaches 9435, run /review on MIXED_15 and open the mixed m_π = 15 PR from its own
   branch (Part of #31). Fix BR MINOR items 3–4 first.
2. Collect jdfs2 (`summary.sh`): full agreement on all four α, plus the reversed-order hard tasks,
   gives a two-program result for m_π ∈ {45, 75, 39, 65}, and then its own PR.
3. Collect j3dfs (2,2,2) at 195. Try to prove the lift conjecture, since it would reduce (2,2,2)
   to the lower levels. After that, (3,3,1) and (4,2,1) with jdfs.

### 2026-11-29: pass 25

Preflight: last pass's logs and checkpoints committed (b99c57d). No search was running except
jdfs2b's reversed-order run.

1. **rsat finished: Σ_R is 9435/9435 UNSAT, 0 SAT.** So Σ_R is NONE by two independent programs,
   `rsearch.rs` and `rsat.py`. `MIXED_15.md` is finalized, with Part C no longer pending, and
   `audit_mixed15.py` checks the run logs against the checkpoints: ALL CHECKS PASSED. Fixed in passing:
   - BR MINOR items 3 and 4, applied (`pass20_descent`, `pass20_noncyclic` line 19);
   - the status line of `pass16_R/SPEC.md:3`;
   - the stale rsat summary file;
   - the misleading "Consequence (conditional on rsat)" heading.
2. **Referee of MIXED_15** (`structure/pass25_review/REFEREE_MIXED15.md`): **correct with fixes,
   no blocker**.
   - The referee checked the Łaba–Londner Thm 1.1, Thm 6.1 and Cor 6.2 statements word for word against
     the arXiv PDF, and read `rsearch.rs` and `rsat.py`'s encoding, finding both faithful to Σ_R.
   - It also wrote `qcomp_indep.py`, an independent second program for the 1575 complements of Q.
     They are all C/D translates.
   - **F1 (FIX), applied:** `pass20_descent` L1 needs B's tiling to bound α_p ≤ v_p(|B|) + 1. That
     sentence is added [own argument, unreviewed].
   - MINOR items applied: F2 (solver wording), F4, F5 and F7.
   - MINOR items not yet applied: F3, F6, F8, F9 and F10 (labels and cross-references, listed in the
     report).
   - This is one referee. /review uses two, so a second fresh referee is still needed before the PR.
3. **(J_α) at n = 195 for α ∈ {(3,2,1), (2,3,1), (2,1,2), (1,2,2)}: NONE by two programs** (jdfs
   and jdfs2: task-by-task agreement on 29 415 / 47 685 / 23 443 / 36 445 tasks, 0 disagreements)
   [numerical: two programs, validated, unreviewed].
   - The write-up is `J_ALPHA.md`, with `audit_jalpha.py` (ALL CHECKS PASSED).
   - Claim E: no period lattice with m_π ∈ {45, 75, 39, 65} and a cyclic π-part of Z^44/Λ.
   - Caveats:
     - Both programs rely on the C/D fibre lemma (pass21 §2), which has **never been refereed**.
     - jdfs2 in its default order follows the same search tree as jdfs.
     - The reversed-order run is at 7/67.
     - BR's extension beyond m_π = 15 has not been refereed.
   - The 51 vs 67 TIMEOUT counts are reconciled: 67 tasks ever timed out, 51 remained after runs 1–3.
4. **(J_{2,2,2}) at n = 195: j3dfs finished, 123 913/123 913 UNSAT** (weights sum to 38025²)
   [numerical: one program]. Together with LL-odd Thm 1.2 this would exclude m_π = 195 with a
   cyclic π-part. That rests on one program.
   - **Second program `structure/pass25_j222b/cover.rs`**, written without reading j3dfs.
     - It uses its own U-symmetry argument; its tasks map one-to-one onto j3dfs's with equal weights.
     - Phase 2 is an exact cover by cell (j3dfs uses prime-by-prime packing).
     - Validation: 23/23 counts, 6290 n = 30 per-task counts and 172/172 brute-force counts agree.
       Witnesses pass both checkers, and corrupted witnesses are rejected.
     - Weak SAT-finding: the unfixed n = 105 positive control did not finish in 100 s.
     - n = 195: 20 981/123 913 done at 12:13, all UNSAT, 0 disagreements. The run is detached
       (PID in `logs/pids.txt`, in `structure/pass25_j222b/cited.tar.gz`), with an estimated 3–8 h left. Resume with `./run195.sh`; never run
       two copies on the same ck file. Its checkpoints are untracked until the run finishes.
   - Phase 1, which assigns 5, 7, 11 and 13 in increasing order, is close to what j3dfs does.
5. **Lift conjecture: stuck** (`structure/pass25_lift/LIFT.md`) [own argument, unreviewed].
   - Proved: Lemmas 1–5 (packing form, line residues, the overlap lemma using multiplicativity,
     wall rules, orientation cycle). They are checked by `lines.py` with 0 failures.
   - They do not exclude genuine solutions, because the general brick tilings of pass 24 §2.5 satisfy
     them all.
   - The exact gap is the residue on the part of the plane that ψ([n/ℓ]) does not cover. The smallest
     open sub-case is "Case L": 13 large primes stacked over one rectangle.
   - New numerics: 0 genuine solutions at n = 42, 66, 70 and 78 (complete sweeps), and at n = 105
     (40 885/40 885). So the chain 13, 169 inside [n] is not what makes it work.

Dead ends:
- The lift conjecture by line-residue and overlap arguments alone fails: everything derived holds
  for the non-multiplicative mixed brick tilings too. A proof needs the chains inside the slabs.
- Decreasing prime order in cover.rs: 0 of 28 hard tasks in 20 s, against 23 of 28 for increasing.

Frontier (J_ALPHA.md last section):
- Excluded for all group types: m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}; and 15 (`MIXED_15.md`,
  one referee, fixes pending, no /review).
- Cyclic π-part only: m_π ∈ {45, 75, 39, 65} (two programs) and 195 (one program).
- Smallest open cases:
  1. non-cyclic π-part at 39, 45, 65 and 75;
  2. m_π = 117, which needs (J_{3,1,2});
  3. m_π = 135, which needs (J_{4,2,1});
  4. m_π = 169, which needs (b_2^13).
- 585 is the first m_π where Theorem D's hypothesis (H) fails.

Next ideas, ranked:
1. A second fresh referee on MIXED_15. Apply F3, F6, F8, F9 and F10, then open the m_π = 15 PR
   from its own branch (Part of #31).
2. Referee the C/D fibre lemma (pass21 §2) and BR's extension, then open a J_ALPHA PR.
3. Collect cover.rs at n = 195 for a two-program (2,2,2). Then run (J_{3,1,2}) and (J_{4,2,1}) with
   jdfs and jdfs2.
4. Non-cyclic π-part at m_π = 45 and 75: extend Lemmas D and P beyond |B′| = 15.

### 2026-11-29: pass 26 (parking stocktake)

`tools/boredom.py` reports **BORED** (19.30 over 25 entries; the last five entries end `Yield: no`),
so this pass parks P11 and attacks nothing. It also merges main into the branch to clear PR #141's
`.gitignore` conflict, keeping both sides.

**Searches still running** in the explorer role's worktree, started last pass:
- `structure/pass25_j222b/cover_run.exe` (second program for (J_{2,2,2}) at n = 195), with the
  checkpoint at `structure/pass25_j222b/out/n195/ck.txt`. At 2026-11-29 it had 115 033 / 123 913
  tasks done UNSAT, 828 tasks TIMEOUT at a 30 s limit awaiting a longer limit, and **0 SAT**
  (snapshot of an uncommitted checkpoint; not checkable from the repo).
  [numerical: one program so far; the run is not finished]
- `structure/pass24_jdfs2/jdfs2b.exe` reversed order (13,11,7,5) on the timeout keys, writing to
  `structure/pass24_jdfs2/out/o195_212/`.
These outputs are untracked until the runs finish. Whoever resumes should commit the checkpoints
and audit them against j3dfs task by task.

**What was learned (passes 1–25):**
- Excluded for every group type: m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13} (`FINITE_LEVEL.md`, the
  SC5 claim of PR #141); and 15 (`MIXED_15.md`: two programs, one referee, fixes F3/F6/F8–F10
  pending, no /review).
- With a cyclic π-part only: m_π ∈ {45, 75, 39, 65} by two programs (`J_ALPHA.md`), and 195 by one
  program (j3dfs) with a second (cover.rs) nearly done.
- All of this is [numerical: two programs, validated, unreviewed] or
  [own argument, unreviewed]. The C/D fibre lemma (pass21 §2) and BR's extension past 15 have never
  been refereed.
- The lift conjecture is stuck at "Case L" (pass 25 §5). Line-residue and overlap arguments alone
  cannot settle it.

**What remains, ranked:**
1. A second fresh referee on MIXED_15. Apply F3, F6, F8, F9 and F10, then open the m_π = 15 PR.
2. Referee the C/D fibre lemma and BR's extension, then open a J_ALPHA PR.
3. Finish cover.rs at n = 195, which gives a two-program (2,2,2) result. Then (J_{3,1,2}) and
   (J_{4,2,1}) for m_π = 117 and 135.
4. The non-cyclic π-part at m_π = 45 and 75.
5. The lift conjecture's Case L.

Yield: no

## Log

- 2026-12-03: added the three significance fields (Why it matters, Significant result, Stop when) under the Statement (#165). Judgement only; no claim or label changed.
- 2026-12-03: answered the review of 9a99925: Significant result no longer misstates the lift conjecture.
- 2026-12-03: answered the review of 0135ebe: the stronger conjecture's label now says only "not
  found in the works listed under Known".
- 2026-12-03 (author, #180, PR #304): 100 cited witnesses in `independent/out/` and `general/out/`
  packed into `cpsat_w.tar.gz`, `m3_gtile4.tar.gz`, `x_gtile6.tar.gz`; pointers updated, audits
  byte-identical. No claim changed.
- 2026-12-03 (author, #180): 107 cited outputs left loose in `structure/pass18_noncyclic`, `pass21_jalpha`,
  `pass22_jdfs`, `pass23_jcheck`, `pass24_j222`, `pass25_j222b` and `pass25_lift` packed into one
  `cited.tar.gz` per folder (files the audits read stay loose); tracked files under
  `search/smooth-colouring/` 729 → 629; pointers updated, audits byte-identical. No claim changed.
