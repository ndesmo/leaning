# Mathematics referee report on `search/smooth-colouring/FINITE_LEVEL.md` (pass 19)

Referee: independent subagent. I did not read the author's journal (`notes/smooth-colouring.md`).

## Verdict

**I found no error that blocks the PR.** Every step of the reduction chain checks out: Lemma A,
the quantifier, Theorem 2 (with Lemmas V and C and dilation D), and Theorem 1. The two search
families encode (b_i^p) correctly. The symmetry breaking is sound, and the audit passes. All
findings below are **fix wording** items.

## What I checked

1. **The finite statement (§2.1).** (b_i^p) is well defined. In Z_{p^{i+1}} x Z_{195/p} the
   order-p subgroup is unique because p does not divide 195/p. Each fibre is a coset of
   p^i Z_{p^{i+1}}, so it has p points. With 195/p fibres that makes 195 points, which is
   consistent with injectivity.
2. **The large-prime completion.** There are 19 primes in (97, 195]. Each satisfies 2q > 195, so
   it divides only m = q. Searching the 25 primes <= 97 and requiring "partial fibres injective
   and inside one coset" is equivalent to (b_i^p). The free slots number exactly
   195 - 176 = 19. Empty fibres may take any coset.
3. **Lemma A (`structure/pass2.md` §2).**
   - Reducing mod Λ preserves the direct sum because L + Λ = L.
   - The Hall split and the CRT choice of k give kG = G_π.
   - Dilating A by k (gcd(k, 195) = 1) uses Horak–Kim Thm 8 or the finite Frobenius proof given
     there. Both are valid, and |kA| = |A|.
   - The restriction to cosets of H = G_π is correct, and |B_g| = |H|/195 = m_π.
   - ψ = kφ is surjective onto H.
4. **Quantifier (§2.2 step 2).** Per(L) contains every period lattice and has finite index. Its
   m_π divides m_π(Λ). The excluded set S = {1, 3, 9, 27, 81, 5, 25, 125, 13} is closed under
   divisors, so "m_π(Per(L)) ∉ S" is equivalent to "no period lattice Λ has m_π(Λ) ∈ S". See F2.
5. **Theorem 2 (`composite_B.md` §3), line by line.**
   - Pushing B into H uses D with t = 195/p, which is coprime to p^a; t kills K.
   - The fibres satisfy A_k ⊕ B' = H with |A_k| = p.
   - Lemma C (one χ ≠ 1 with B̂'(χ) ≠ 0 works for all fibres) has a correct proof via
     1_C * 1_B = 1_H and Fourier inversion.
   - Lemma V is correct. y^{p^{e-1}} - ω is the minimal polynomial of ζ over Q(ω) by a degree
     count, and the only Q-relations among the powers of ω are multiples of Φ_p.
   - ord χ = p^j with 1 <= j <= a+1. The case j = 1 gives (a), and j >= 2 gives (b_{j-1}^p) with
     j - 1 <= a. Then Theorem 1 lifts this to (b_a^p).
6. **Theorem 1 (`composite_B.md` §2).** x ↦ px is an injective homomorphism. It maps cosets of
   p^i Z to cosets of p^{i+1} Z, and (a) ⇒ (b_1^p) holds.
7. **The chain in §2.2.** Each m_π ∈ S reduces to (b_4^3), (b_3^5) or (b_1^13), and outcome (a)
   is excluded via (a) ⇒ (b_1^13). The direction of every implication is right.
8. **gtile5/6/7 encoding (`general/gtile5.rs`, `gtile6.rs`, `gtile7.rs`; I diffed gtile6
   against gtile7).**
   - Products are built correctly: each m is attached to its largest prime factor, and y = m/q is
     already assigned.
   - Coset mode checks residue mod q = p^a and distinct digits hh div q. This is exactly
     "every fibre lies in one coset of p^a Z_{p^{a+1}}, injectively". φ(1) = 0 is seeded.
   - gtile5's ext mode with B = {0,1,2} ⊂ Z9 is equivalent, because the only complements of
     {0,1,2} in Z9 are the cosets of 3Z9. The code enumerates them.
   - The split counter at depth 1 is deterministic, so the N parts partition the depth-1 nodes.
   - In gtile5, top = 0..19 is all of the 4 x 5 = 20 depth-0 choices.
   - TIMEOUT is reported whenever nodes > limit.
9. **dfs2/dfs3 encoding (`independent/dfs3.rs`).**
   - The pairwise-difference reformulation (P), with F = {(h,0) : h ∉ p^iZ} ∪ {0}, is correct
     at every level, and F = -F justifies the sign normalisation.
   - `in_f` matches F, and `leaf_check` re-verifies independently.
   - The prefix list does not depend on the HashSet iteration order, because domains after
     forward checking are order-independent. So task ids are stable across `--resume`.
10. **Symmetry soundness.**
    - gtile6/7 use U(Z_{p^{a+1}}) x U(Z_{195/p}). It acts componentwise on (h(2), f(2)), and the
      representatives {0, 1, p, ..., p^a} and the orbit-minimal f(2) values are exactly the
      orbit representatives.
    - gtile5 uses {±1} x U(Z65). Here -1 maps B = {0,1,2} to B - 2, so it preserves the
      complement family.
    - The dfs lex-leader is sound: the lex-minimum of an orbit is a solution, survives forward
      checking, and satisfies the stabiliser test.
    - `--nosym --first` restricts only the first variable to orbit representatives under the
      full Γ.
11. **Independent checker (`independent/direct_check3.py`).** It extends over all primes, then
    checks injectivity and that every fibre is a coset of p^i Z_{p^{i+1}}. This is correct.
12. **Audit.** I ran `python audit_finite_level.py` (1.8 s): **ALL CHECKS PASSED**, and the
    numbers match the §3 table. I also checked that `gtile5/6/7.rs`, `dfs2.rs` and `dfs3.rs`
    have not been modified in git since the runs they produced.

## Findings (all "fix wording"; none blocks the PR)

**F1. §2.2 step 3: Lemma C reads as if it rests on brute force.**
- The text describes how Lemma C was brute-forced and sampled, and that no group of order 125
  was tested. It never says that Lemma C is *proved* in `composite_B.md` §1, from Lemma V and
  Fourier inversion, for every finite abelian p-group.
- A reader could conclude that the p = 5 chain (|H| = 125, 625) rests on an untested lemma.
- Fix: write "Lemma C (proved in `composite_B.md` §1 for all finite abelian p-groups; the
  brute force below is only a sanity check)".

**F2. §2.2 step 2 and §1 "Equivalently": the general equivalence is overstated.**
- Step 2 says "a statement about Per(L) is equivalent to one about every period lattice". That
  holds here only because the excluded set S is closed under divisors.
  - Counterexample to the general form: with S = {9}, a tiling with m_π(Per(L)) = 3 satisfies
    m_π(Per(L)) ∉ S. Yet an index-3 sublattice of Per(L) has m_π = 9.
- Fix: state that S is divisor-closed and that this is what makes the two forms equivalent. Or
  state the claim directly for every period lattice Λ: the reduction applies to any Λ, and that
  form is the stronger and more natural one.

**F3. §2.1, definition of (b_i^p): the coset is written imprecisely.**
- "a coset of p^i Z_{p^{i+1}} x {k}, the unique subgroup of order p": p^i Z_{p^{i+1}} x {k} is
  not a subgroup unless k = 0.
- Fix: "is (c_k + p^i Z_{p^{i+1}}) x {k} for some c_k, where p^i Z_{p^{i+1}} is the unique
  subgroup of Z_{p^{i+1}} of order p".

**F4. `structure/pass2.md` §2, Lemma A step 2 (cited by §2.2 step 1): gcd(k, 195) = 1 is not
fully justified.**
- The note argues "because e is a π-number and k ≡ 1 mod e". That only gives gcd(k, e) = 1.
- One also needs 3, 5 and 13 all to divide e. This holds because 195 divides |G|, so each prime
  of π divides |G_π| and hence its exponent e.
- The conclusion is true. The sentence should give the reason.

**F5. §6, first bullet: "period group G" is ambiguous.**
- "no such colouring whose period group G has its {3,5,13}-part of order 195·m_π". A colouring
  from Lemma A(3) is defined by a homomorphism ψ into some H, and ψ need not be surjective
  (`prime_B_reduction.md`, Revision pass 12, item 2). So "its period group" is not well defined.
- Fix: state it as "the tiling L = ψ^{-1}(B) has a period lattice Λ with (Z^44/Λ)_π of order
  195·m_π, m_π ∈ S", or drop the sentence, since the first sentence already says this.

**F6. §2.2 step 1 label is inconsistent with the header.**
- Step 1 says "refereed once in pass 6", but the header and steps 2–4 say passes 6 and 12.
- Fix: use one consistent label. If pass 12 did not re-read Lemma A, say so explicitly.

**F7. §6 item 4: the list of citations understates what is cited.**
- It says "The citations for D, Rédei and Sands come from secondary sources, and only D is used
  here". Step 1 (Lemma A) also cites Horak–Kim Thm 8, which was read directly and quoted
  verbatim.
- Fix: say that Horak–Kim Thm 8 is cited in Lemma A, read in the original, and that `pass2.md`
  §2 replaces it by a self-contained finite proof. Then nothing used depends on a source that
  was not read.

**F8. §5 reproduction: the gtile5 command does not produce the cited file.**
- `sh run5.sh 9 0,1,2 20 50000000000` writes `out/g5_tmp_$i.txt` and never concatenates them.
  The script comment says it appends to `out/m3_pass2_gtile5.txt`, but it does not.
- So the command does not produce `general/out/m3_pass2_gtile5_Z9_012.txt`, the file the audit
  reads.
- Fix: add the `cat` step to the command, or note that the file is the concatenation of the 20
  tmp outputs.

**F9. §6 "Residual risks" omits one assumption.**
- The audit checks the raw text outputs, not that the committed `.exe` files were built from the
  committed `.rs` sources.
- The sources have not changed in git since the runs, so the risk is small. But apart from the
  gtile7_p13 MD5 check, no rebuild-and-rerun has been done.
- Fix: add one line. A cheap check would be to rebuild from source and re-run a few small
  splits, comparing node counts, since node counts are deterministic.

## Things I looked for and did not find

- No missing case in Theorem 2:
  - non-cyclic H is handled through χ;
  - the j = 1 case gives (a);
  - K is cyclic because it has squarefree order;
  - the part of m coprime to 195 is removed in Lemma A.
- No direction error in the dilation steps: A is dilated by k coprime to 195, and B by 195/p,
  which is coprime to p^a.
- No unsound symmetry reduction in any program used for the top runs.
- No gap between "every parts/tasks file says NONE" and coverage of the whole search tree.
  gtile splits partition the depth-1 nodes, and dfs prefixes come from the same pruned DFS.
