# pass20_descent: a descent lemma for periodic tilings at n = 195, via Coven–Meyerowitz T2

Status: written 2026-11-28 by a pass-20 subagent. **Refereed in pass 21**
(`../pass21_review/REFEREE_DESCENT.md`, no blocking findings); its FIX and MINOR items were applied
in pass 22. Labels:
- [paper: ref, Thm] means quoted verbatim from a source that was actually read (how it was read is
  given in §1);
- [own argument, refereed pass 21; not Lean-checked];
- [numerical: script].

**Summary.**
- **Cyclic G.** Suppose G is cyclic and at most two of 3, 5, 13 divide m. Then a cited theorem of
  Łaba–Londner gives (T2) for A = ψ(T). With (T2), the tiling descends to the single family (J_α) of
  finite problems (§3). The pure members of this family are exactly the (b) problems. The first
  mixed member, (J_{2,2,1}), is **exactly** the pass-16/17 system Σ_R: every A_k is a complement of
  Q (§4, checked by exhaustive enumeration).
  - So **cyclic m_π = 15 reduces to Σ_R without Theorem 4 and without Sands**, and Σ_R is NONE by
    two independent programs (`rsearch.rs`, 6831/6831 tasks; `rsat.py`, 9435/9435 tasks, complete
    pass 25, all UNSAT) [numerical, unreviewed]. [Status updated pass 25.]
    This also rests on the level-1 NONEs of FINITE_LEVEL §3, "Pure (J) = (b)", `qcomp.py` and
    (T1); the full list is in §4.
  - Theorem D (the descent, not the closure) also applies to m_π = 195, by LL-odd Thm 1.2. It
    lands in some (J_α) with α ≤ (2,2,2), and the mixed members (2,1,2), (1,2,2) and (2,2,2) are
    open. [Status pass 25: (2,1,2) and (1,2,2) are NONE at n = 195 by jdfs and jdfs2, (2,2,2) by
    j3dfs (one program) [numerical, unreviewed]; see `../../J_ALPHA.md`.]
- **What it cannot do.** It cannot lower the *level*. Every cyclic case lands on some (J_α), and
  there are infinitely many of these. So the route cannot exclude all periodic tilings unless the
  level problem is solved.
- **Non-cyclic G.** Nothing in the literature applies. A per-character analogue of T2 holds on all
  seven witnesses tested: six non-cyclic ones plus one cyclic one, `lift_9_25` (§5).

## 1. Sources read

- [paper: Łaba–Londner, "Combinatorial and harmonic-analytic methods for integer tilings",
  arXiv:2106.14042v3, Forum Math. Pi 2022] — **LL-FMP**. The arXiv PDF was read in full via
  `pdftotext` (§1 and §6 used).
- [paper: Łaba–Londner, "The Coven-Meyerowitz tiling conditions for 3 odd prime factors",
  arXiv:2106.14044v3, Invent. Math. 2023] — **LL-odd**. The HTML was read by a fetch subagent: the
  abstract, Thm 1.2, §2.1 and §2.4. Only the first part of the paper was read. The arXiv listing
  has no journal reference; "Invent. Math. 2023" was not checked against a source.
- [paper: Łaba–Londner, "… 3 prime factors: the even case", arXiv:2207.11809v2] — abstract and
  Thm 1.2, read by the fetch subagent.
- [paper: Łaba–Londner, "Splitting for integer tilings", arXiv:2407.11374] — **listing abstract
  only**; the body was not read.
- Coven–Meyerowitz 1999 was not re-read this pass. Its Theorem 1.1 bullets are quoted as LL-FMP
  restates them. Pass 18 read CM in the original (`../pass18_thm4/THEOREM4.md` §2).

### Quotes (verbatim; LaTeX symbols restored)

**LL-FMP Thm 1.1 (restating CM [2]).** "Let S_A be the set of prime powers p^α such that
Φ_{p^α}(X) divides A(X). Consider the following conditions.
- (T1) A(1) = ∏_{s∈S_A} Φ_s(1),
- (T2) if s_1, …, s_k ∈ S_A are powers of different primes, then Φ_{s_1…s_k}(X) divides A(X).

Then: if A satisfies (T1), (T2), then A tiles Z; if A tiles Z then (T1) holds; if A tiles Z and |A|
has at most two distinct prime factors, then (T2) holds."

**LL-FMP Corollary 6.2.** "Let A ⊕ B = Z_M, where M = p_1^{n_1} p_2^{n_2} p_3^{n_3} … p_K^{n_K}.
Assume that for each i ≥ 3, the prime factor p_i divides at most one of |A| and |B|. (This happens
e.g., if n_i = 1 for i ∉ {1, 2}). Then both A and B satisfy (T2)."
- The proof is an induction on K. It strips a prime p_K that does not divide |A| (or |B|) using
  Tijdeman's theorem and the subgroup reduction.

**LL-FMP Theorem 6.1 (Subgroup reduction).** "Assume that A ⊕ B = Z_M, where M = ∏_{i=1}^K p_i^{n_i},
and that: (i) there exists an i ∈ {1, …, K} such that A ⊂ p_i Z_M, (ii) (T2) holds for both A' and
B' in any tiling A' ⊕ B' = Z_{N_i}, where N_i = M/p_i, |A'| = |A|, and |B'| = |B|/p_i. Then A and B
satisfy (T2)."

**LL-odd Thm 1.2** (also restated as Thm 1.1 of the even paper). "Let M = p_i^2 p_j^2 p_k^2, where
p_i, p_j, p_k are distinct odd primes. Assume that A ⊕ B = Z_M, with |A| = |B| = p_i p_j p_k. Then
both A and B satisfy (T2)."

**LL-odd Prop 2.1** (standard complement). "Let A ⊕ B = Z_M. Then A^♭ ⊕ B = Z_M if and only if B
satisfies (T2)." Here A^♭(X) = ∏_ν ∏_{α_ν ∈ 𝔄_ν(A)} (1 + X^{M_ν p_ν^{α_ν−1}} + ⋯ +
X^{(p_ν−1) M_ν p_ν^{α_ν−1}}), with 𝔄_ν(A) = {α_ν ∈ {1, …, n_ν} : Φ_{p_ν^{α_ν}} | A}. This was
quoted by the fetch subagent; M_ν = M/p_ν^{n_ν} is my reading of the notation. §2 below re-proves
what is used, so nothing depends on this quote.

**Splitting paper** (listing abstract only, not checked against the theorem). It proves the CM
conjecture for "tilings of period M = p_1^{n_1} p_2^{n_2} p_3^{n_3} with p_1 > p_2^{n_2−1}
p_3^{n_3−1}".
- With π = {3, 5, 13} and p_1 = 13, this needs 3^{n_3−1} 5^{n_5−1} < 13. Then m is not divisible by
  both 3 and 5, so the case is already covered by Cor 6.2.
- p_1 ∈ {3, 5} is impossible.
- **So it adds nothing at n = 195.**

**Non-cyclic groups.** None of the papers read states anything for non-cyclic groups. Everything is
about Z_M.

## 2. Lemmas [own argument, refereed pass 21; not Lean-checked]

Notation: G is a finite abelian group, Ĝ its dual. For a multiset X on G and χ ∈ Ĝ,
X̂(χ) = Σ_x χ(x), and Z(X) = {χ ≠ 1 : X̂(χ) = 0}.

**L0 (tiling criterion).** A ⊕ B = G (as sets) iff |A||B| = |G| and Z(A) ∪ Z(B) = Ĝ \ {1}.

This also holds for multisets A, B, and then it forces A and B to be sets. *Proof:* 1_A * 1_B = 1_G
iff the transforms agree. Mass |A||B| = |G| and pointwise value 1 force multiplicity 1. ∎

**Lemma D (exact descent criterion).** Let A ⊕ B = G and K ≤ G, and let π: G → G/K. The following
are equivalent:
- (a) π is injective on A, and π(A) ⊕ B0 = G/K for some B0;
- (b) there is a set B0 ⊆ G/K with |B0| = |B|/|K| and B̂0(χ) = 0 for every χ ∈ K^⊥ \ {1} with
  Â(χ) ≠ 0.

*Proof.* The dual of G/K is K^⊥, and the transform of π_*(1_A) at χ ∈ K^⊥ is Â(χ). Apply L0 to the
multiset π_*(1_A) in G/K. ∎

- Sufficient condition: B + K = B. Then B0 = π(B) works, because B̂ = |K|·B̂0 on K^⊥.
- In our setting π∘ψ is again a homomorphism Z^44 → G/K, injective on T. So **(a) is a periodic
  tiling at n = 195 with m replaced by m/|K|.**
- Lemma D is the general form of pass-19 Lemma 2 and of its quotient step: B matters only through
  its zero set.

**L1 (standard complement, cyclic case; Fourier form of CM Thm A / LL-odd Prop 2.1).** Let
M = ∏_p p^{n_p} and identify Z_M = ∏_p Z_{p^{n_p}} (CRT). Let A ⊆ Z_M satisfy (T1). For each p with
p | |A|, let α_p be the unique level with Φ_{p^{α_p}} | A. It is unique because by (T1)
|A| = ∏_{s∈S_A} Φ_s(1), and Φ_{p^j}(1) = p; at n = 195 each p ∈ π occurs exactly once.
(Pass 25, referee F1 (`../pass25_review/REFEREE_MIXED15.md`): (T1) for A alone does not bound α_p
the way Theorem D uses it. The bound comes from B: B also tiles, and (T1) for A and for B with
|A||B| = M puts each prime power p^j | M (1 ≤ j ≤ n_p) in exactly one of S_A, S_B. Since
Φ_{p^j}(1) = p, B carries v_p(|B|) = n_p − 1 levels, so n_p = v_p(|B|) + 1 and α_p ≤ v_p(|B|) + 1. E.g. at m_π = 15, v_3(|B|) = 1, so α_3 ≤ 2: if 3 and 9 were both in S_B,
then 9 | |B| = 15. [own argument, unreviewed])

Put L_p = {1..n_p} \ {α_p}, with L_p = {1..n_p} if p ∤ |A|. Define
B_p = {Σ_{l∈L_p} c_l p^{l−1} : c_l ∈ [0, p)} ⊆ Z_{p^{n_p}} and B^♭ = ∏_p B_p. Then:
1. |B^♭| = M/|A|.
2. For χ = (χ_p)_p, B̂^♭(χ) = 0 iff some χ_p has order p^j with j ∈ L_p.
3. **A ⊕ B^♭ = Z_M iff A satisfies (T2).**

*Proof.*
- Fix p, and let χ_p have order p^j ≥ p. Then B̂_p(χ_p) = ∏_{l∈L_p} Σ_{c<p} ζ^{c p^{l−1}}, where ζ
  is a primitive p^j-th root of unity. Take each factor in turn:
  - l = j: the factor is 1 + ω + ⋯ + ω^{p−1} with ω a primitive p-th root, so it is 0;
  - l < j: ζ^{p^{l−1}} has order p^{j−l+1} > p, so the factor is (ζ^{p^l} − 1)/(ζ^{p^{l−1}} − 1) ≠ 0;
  - l > j: the factor is p.
- So by L0 the tiling holds iff Â vanishes at every χ ≠ 1 whose components each have order 1 or
  p^{α_p}.
- Such a χ has order s = ∏_{p∈P} p^{α_p}, where P is its support. Vanishing at one character of
  order s is the same as Φ_s | A (Galois). So the condition is exactly (T2). ∎

**L2 (descent step).** Suppose A ⊕ B^♭ = Z_M and α_p < n_p for some p, or p ∤ |A| and n_p ≥ 1.
Then n_p ∈ L_p, so B_p = B_p' ⊕ K_p, where K_p = p^{n_p−1} Z_{p^{n_p}} is the subgroup of order p.
So B^♭ + K_p = B^♭, and Lemma D gives a tiling of Z_{M/p} by π(A), with π injective on A.

The image A' satisfies S_{A'} = S_A ∩ {divisors of M/p}. This is because characters of Z_{M/p} are
the characters of Z_M trivial on K_p. So the α_p are unchanged.

## 3. Theorem D (cyclic descent to the family (J_α)) [own argument, refereed pass 21; not Lean-checked; cites LL]

**Definition (J_α).** Let α = (α_3, α_5, α_13) ∈ Z_{≥1}^3 and M_α = 3^{α_3} 5^{α_5} 13^{α_13}.
(J_α) holds if there is a homomorphism ψ: Z^44 → Z_{M_α} such that, with A = ψ(T) taken as a
multiset, Â(χ) = 0 for every χ ≠ 1 whose components χ_3, χ_5, χ_13 each have order 1 or
p^{α_p}.

Equivalently, Φ_s | A for the seven values s = ∏_{p∈P} p^{α_p} with ∅ ≠ P ⊆ π. Injectivity on T is
then automatic, by L0 with B^♭.

**Theorem D.** Let G be cyclic with |G| = 195m, and let ψ(T) ⊕ B = G be a periodic tiling at
n = 195, with G = Z^44/Λ. Assume

  (H) at most two of 3, 5, 13 divide m, or v_3(m) = v_5(m) = v_13(m) = 1.

Then (J_α) holds for some α with α_p ≤ v_p(|G|), and α_p = 1 whenever p ∤ m. Conversely, (J_α)
gives a periodic tiling with m dividing ∏ p^{α_p − 1}: ψ(T) ⊕ B^♭_α = Z_{M_α} if ψ is onto, and
otherwise B^♭_α restricted to H = ψ(Z^44) tiles H. This is harmless for exclusion.

The statement is for the given Λ. Every quotient Z^44/Λ with Λ ⊆ Per(L) surjects onto
Z^44/Per(L), so Z^44/Per(L) is cyclic iff some Λ gives a cyclic G. The m_π = 15 consequence below
is stated for Λ = Per(L), as in the FINITE_LEVEL §2 quantifier remark. For an arbitrary period
lattice Λ whose Hall {3,5}-subgroup H(Λ) is cyclic (Z^44/Λ itself need not be cyclic), apply
Theorem D not to Z^44/Λ but to the reduced tiling ψ^{-1}(B) of Lemma A step 0, whose period lattice
ker ψ has cyclic quotient G = (Z^44/Λ)_π, with m = |G|/195: this is the bridge BR of
`../../MIXED_15.md` §3.1 [refereed pass 24, `../pass24_review/REFEREE_BRIDGE.md`; not
Lean-checked]. [Added pass 25, REFEREE_BRIDGE MINOR 3.]

*Proof.*
- **T1 and T2.** Put A = ψ(T) ⊆ Z_{|G|}. (T1) holds because A tiles (LL-FMP Thm 1.1, bullet 2).
- (T2) holds under the first alternative of (H) by LL-FMP Cor 6.2: the shared primes of |A| = 195
  and |B| = m are at most two, and every other prime divides only one of them.
- Under the second alternative, write |G| = 195² m' with gcd(m', 195) = 1. Induct on M = 195² m'
  with P(M) = "(T2) holds for both tiles in every tiling of Z_M with |A| = 195".
  - Base M = 195²: LL-odd Thm 1.2, since |A| = |B| = 195.
  - Step: take a prime p | m'; it is coprime to |A| = 195. Tijdeman dilation gives a tiling with
    Ã(X) = A(X^p) ⊂ pZ_M. LL-FMP Thm 6.1 applies, with hypothesis (ii) given by P(M/p). Then (T2)
    for A follows from Ã, because S_A has no power of p and Φ_s(X) | A(X^p) ⇔ Φ_s | A for p ∤ s.
  - The induction is on M, not on the number of primes, so v_p(M) ≥ 2 is covered. (This is LL's
    argument from the proof of Cor 6.2, reused, not a quoted statement.)
- **Descent.** By L1, A ⊕ B^♭ = Z_{|G|}. Apply L2 repeatedly. Each step either removes a prime not
  dividing 195 or lowers some n_p > α_p. The step preserves the homomorphism property, injectivity,
  the tiling (with the new standard complement) and the α_p.
- It stops at |G'| = M_α, where L1 for Z_{M_α} gives (J_α).
- The converse is L1. ∎

**Properties.**
- **Monotone** [own argument, refereed pass 21; not Lean-checked]: (J_α) ⇒ (J_{α+e_p}). Compose
  with x ↦ px on the p-component. A character of order p^{α_p+1} or 1 pulls back to one of order p^{α_p} or 1, as in Theorem 1 of
  `composite_B.md`.
- **Pure members = the (b) problems** [own argument, refereed pass 21; not Lean-checked]:
  (J_{(i+1)e_p + rest 1}) ⇔ (b_i^p).
  - In Z_{p^{i+1}} × Z_{195/p}, the condition says two things. First, every fibre A_k over
    Z_{195/p} has Â_k(χ) = 0 at every χ of order p^{i+1}, which makes A_k a union of cosets of
    p^i Z. Second, the fibre sizes are all equal to p.
  - So each fibre is one coset. This is consistent with Theorem 2, which proves the same thing
    without T2, and for non-cyclic G too.
- **Excluded so far** [numerical, FINITE_LEVEL.md §3]: every α ≤ (5,1,1), (1,4,1) or (1,1,2).

**Consequence** (descent only; the heading said "conditional on rsat" until pass 25, but nothing in it uses rsat). Take cyclic G with m_π = 3^a 5^b (or 3^a 13^c, or 5^b 13^c),
any exponents, and any part coprime to 195. Then the tiling lies in some (J_α) with α_13 = 1 (or the
analogous vanishing coordinate). For m_π = 15 the only mixed member is (J_{2,2,1}) (§4).

## 4. (J_{2,2,1}) = Σ_R exactly

**[own argument, refereed pass 21; not Lean-checked + numerical: `qcomp.py`]**
- Take G = Z9 × Z25 × Z13 and fibres A_k over Z13. Separate the ξ-sum in Â(χ_9, χ_25, ξ), as in
  pass-19 Lemma 2. Then (J_{2,2,1}) ⇔ |A_k| = 15 and Φ_9, Φ_25, Φ_225 | A_k for all k. By L1 this is
  A_k ⊕ Q = H with Q = {0,1,2} × {0..4} = B^♭.
- `qcomp.py` enumerates **all** complements of Q in Z9 × Z25 by exact cover, with no symmetry. There
  are **1575**, and the set equals the set of C_s- and D_t-translates of `../pass16_R/SPEC.md` §1
  (1215 C-sets plus 375 D-sets, with 15 P-cosets in both). Output: `qcomp.out`.
- **So (J_{2,2,1}) is exactly the system Σ_R** that `../pass17_R_sat` is deciding.
- With Theorem D, a complete UNSAT for Σ_R closes **every cyclic tiling with m_π = 15**. This route
  does not use Theorem 4, Sands, the aperiodicity case split, or (c_{2,2}). It uses:
  - LL-FMP Cor 6.2, LL-FMP Thm 1.1 bullet 2 ((T1), from CM), and L0–L2;
  - the exclusion of the members (1,1,1), (2,1,1) and (1,2,1), which are (a), (b_1^3) and (b_1^5)
    by "Pure (J) = (b)". That rests on the FINITE_LEVEL §3 searches [numerical, with symmetry
    breaking]: either the level-1 rows directly, or the top rows plus Theorem 1 monotonicity
    (`composite_B.md`);
  - `qcomp.py` (the identification with Σ_R) and the rsat UNSAT.
- Status (updated pass 25, 2026-11-29): Σ_R is NONE by two independent programs: `rsearch.rs`
  (6831/6831 tasks, `../pass16_R/`) and `rsat.py` (9435/9435 checkpoints in
  `../pass17_R_sat/out/n195_R.tar.gz`, all UNSAT, runs 1–5) [numerical: two independent programs,
  unreviewed; both with symmetry breaking, no proof certificate]. For the combined chain and its
  audit see `../../MIXED_15.md` and `../../audit_mixed15.py`.
- (c_{x,y}) is the sub-case of (J_{x,y,1}) where every fibre is a P-coset. So the (c_{3,2}) and
  (c_{2,3}) NONEs do **not** settle (J_{3,2,1}) or (J_{2,3,1}).

## 5. Non-cyclic G, and where descent genuinely fails

**No T2 theory exists for non-cyclic G.** The levels of a non-cyclic p-group do not form a chain,
so there is no analogue of B^♭.

I tested a per-character analogue, GT2: if X̂(χ_p) = 0 for Sylow characters χ_p, p ∈ P,
|P| ≥ 2, then X̂(∏ χ_p) = 0. `nc_descent.py` ran it on all seven valid pass-18 witnesses
(n = 30 and 105). Six are non-cyclic; `lift_9_25` (G = Z9 × Z25 × Z7 ≅ Z1575) is cyclic. **GT2
holds for both A and B in all of them** (`nc_descent.out`), so the non-cyclic support is six
witnesses [numerical: single script, numeric zero test with tolerance 1e-7].

`nc_descent.py` also tests Lemma D over **all** subgroups K with any B0 (exact cover) for the
n = 30 witnesses. All three aperiodic n = 30 witnesses **do** descend: K of order 2 or 3 works for
some B0. Pass 19's "K = 0" refers only to its own zero-pattern quotient, not to Lemma D.

**Where descent fails (the precise obstruction)** [own argument, refereed pass 21; not Lean-checked]:
- In cyclic G every K ≠ 0 contains some K_p.
- If A + K_p = A for every p | m, then no K works, because π is not injective on A. The pure (b)
  solutions are like this, since their fibres are K_p-cosets.
- Explicit examples: the genuine level-4 witnesses at n = 12, 30, 60 in Z243 × Z_{n/3}. These are
  cyclic with m = 81 (`../../general/out/g7_n195_hd243/ctl_splits.txt`, FINITE_LEVEL §4). They admit
  **no** descent to any smaller m.
- With T2 the dichotomy is exact for the standard complement: B^♭ descends iff some α_p < n_p.
- So the descent lemma reduces m only down to its level profile ∏ p^{α_p−1}, never below. This is
  the open level problem again, not a gap in the argument.

## 6. Verdict

**Own arguments** [own argument, refereed pass 21; not Lean-checked; conditional on the cited LL
results]:
- Lemma D.
- L1 and L2.
- Theorem D: under (H), every cyclic periodic tiling at 195 lies in some (J_α).
- Pure (J) = (b).
- (J_{2,2,1}) = Σ_R, using the exhaustive enumeration in `qcomp.py`.

**Closure route.** Cyclic m_π = 15 (for Λ = Per(L); for an arbitrary period lattice see the bridge
BR in `../../MIXED_15.md` §3.1) reduces to Σ_R by a route independent of Theorem 4. Σ_R is NONE by
`rsearch.rs` and `rsat.py` (two independent programs, both complete) [status updated pass 25]. It also rests on the level-1 (b) NONEs of FINITE_LEVEL §3 (or the
top rows plus Theorem 1), "Pure (J) = (b)", `qcomp.py` and (T1); see §4.

**Not covered.**
- Cyclic G where 3·5·13 | m and some exponent is ≥ 2 (for example m_π = 585): T2 is open. Neither
  LL-odd/even (which need exactly M = (pqr)², |A| = |B| = pqr) nor the Splitting class applies.
- All non-cyclic G.
- All higher (J_α): there are infinitely many, and they are monotone in α, so excluding them all
  needs a level bound. The general Lemma S is refuted.

**Can this route exclude ALL periodic tilings at 195?** No, not by itself. It turns each cyclic case
under (H) into one finite problem (J_α). It cannot bound α, so periodic tilings at 195 stay open.

**Conjectured.**
- (T2) holds for every tiling of a cyclic group by A = ψ(T_195). This is the CM conjecture for
  |A| = 195.
- A GT2-type statement holds in non-cyclic groups. It has numerical support on six non-cyclic
  witnesses only.

**Refuted.** "Every tiling descends to smaller m." The cyclic level-4 witnesses with m = 81 are
counterexamples; the true floor is the level profile.

## Reproduction (from this directory)

```
python qcomp.py > qcomp.out                     # ~10 s; prints 1575 / 1575 / equal: True
python nc_descent.py ../pass18_noncyclic/wit/w30_*.txt ../pass18_noncyclic/wit/lift_*.txt > nc_descent.out
```

(`bad_w30.txt` is the deliberately invalid witness and is excluded.) `../pass18_noncyclic/wit/` is packed in
`../pass18_noncyclic/cited.tar.gz` (issue #180); unpack it first, from the repository root:
`tar xzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz`.

Next steps:
1. ~~Let rsat finish.~~ Done (pass 25: 9435/9435 UNSAT).
2. Write a (J_α) solver. This is fibre-free and needs only the seven Φ_s conditions, as linear
   equations on counts over Z_{M_α}. Run it on (3,2,1), (2,3,1), (2,1,2) and (1,2,2), with controls
   at n = 30 and 105.
3. Read LL-odd §3 onward for any classification at M = 195² that would settle (J_α) for α ≤ (2,2,2)
   directly.
