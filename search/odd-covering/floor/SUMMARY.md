# Floor sweep (2026-12-01)

**Claim ([Lean] since 2026-12-04: `OddCoveringOC6.no_odd_distinct_covering`, with every certificate checked in Lean; see Labels).** An odd distinct
covering of ℤ must have lcm Q ≥ 121,750,145,141,625 ≈ 1.2·10¹⁴. That is, no such covering has lcm ≤ 121,750,145,141,624.
- Conditional on Lemma B′ and the profile reduction below (OC5), and on the density step named at the end of this bullet: [Lean] since 2026-12-03
  (`OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`), before that
  [own argument, reviewed 2026-12-01: two independent reviewers, see Review (pass 7)]. The
  restriction to abundant profiles also uses the density step (a covering by distinct moduli
  1 < d | Q forces σ(Q) ≥ 2Q), [Lean] since 2026-12-03 (`OddCoveringDensity.covering_sigma`,
  `covering_profile`). The whole implication "every abundant profile with N_e ≤ X passes a check
  ⇒ no odd distinct covering with lcm ≤ X", including reading off the profile of an odd lcm, is
  [Lean] since 2026-12-03 (`OddCoveringFloor.no_odd_covering`, `odd_profile`).
- Uses **neither** DLLY's 45 | Q **nor** Schroeder's ω ≥ 9.
- If B′ holds, this beats Wu's 1.53·10⁹ (Lean) and Schroeder's 9.70·10⁹ by about 4 orders of
  magnitude.

Labels: OC5 (Lemma B′ and the profile reduction) [Lean] (`tree_profile_no_covering`,
`cond_profile_no_covering`); the density step [Lean] (`OddCoveringDensity.covering_sigma`, `covering_profile`); the implication from the per-profile checks to the lcm bound [Lean]
(`OddCoveringFloor.no_odd_covering`); per-profile checks [numerical: exact
rationals, checked by an independent script]; of these, the worst certificate (profile
(5,4,2,2,1,1,1,1), V = 66019241791/66284064000) is [Lean] (`OddCoveringCerts.certified_worst`,
2026-12-03), and the evaluator it uses is proved equal to V (`OddCoveringCerts.Vsum_eq_VsumQ`). The enumeration (every abundant profile with N_e ≤ X is dominated by a listed profile in `enumAb X`, so that only their certificates are needed) is [Lean] (`OddCoveringEnum.dominated_enumAb`, `OddCoveringEnum.no_odd_covering_enum`, 2026-12-03); that the list has 6,524 profiles, exactly the maximal certified ones, is checked in Python. Of the 6,524 listed certificates, 1,395 are [Lean] (the parts with an empty tail or first tail exponent b = 5, …, 19, in generated files `halfline_lt/Proofs/OddCoveringCerts/` from `lean_certs.py`, checked over ℕ by `OddCoveringCertsNat.certified_treeN`/`certified_condN`, 2026-12-03); the other 5,129 (b = 1, …, 4, split by tail prefix, `OddCoveringPre`, files `R0` … `R14`) are [Lean] since 2026-12-04, so all 6,524 are (`OddCoveringCertsAll.certs_all`), and the claim is [Lean] (`OddCoveringOC6.no_odd_distinct_covering`, 2026-12-04, #293). That the Lean list has 6,524 profiles is still checked only in Python; the Lean proof does not need it.
Novelty: web search 2026-12-01 found no lcm bound above Schroeder's claimed 9.7·10⁹ (literature passes 2 and 4 in `../LITERATURE-pass*.md`).
Re-checked 2026-12-03 (`../LITERATURE-pass8.md`): no public bound ≥ 1.2·10¹⁴ and no resolution
found. The largest other public claims are Gokalp's Q ≥ 10¹⁰ (Zenodo 24739895 v2, 2 Dec 2026,
conditional on lemmas of Dai–Li–Li–Yi that he does not re-prove) and his Q ≥ 10⁸ (Lean).

## Lemma B′ (the tree/cond form of `../adaptive` Lemma B)

**Measure.**
- Process the primes of L in increasing order, and draw x_q one prime at a time.
- A class a_d with d = m·p^l (p the largest prime of d, m | L_{<p}) is *active* at stage p if
  x_{<p} ≡ a_d (mod m).
- At prime p, with caps c_{p,1..e}, each node of the residue tree mod p^{l−1} zeroes c_{p,l}
  children (active ones first). Each remaining child gets mass/(p − c_{p,l}).
- So, given any prefix, every class mod p^l has mass ≤ M_p(l) = ∏_{i≤l} 1/(p − c_{p,i}).
- The first prime may instead use "cond": the uniform measure on the complement of its pure
  classes (the classes whose modulus is p^l, at most one per level since the moduli are
  distinct). Their union has density ≤ w = Σ_l p^{−l} < 1/2, so the complement has size
  ≥ (1−w)p^e, and by a union bound M(l) = min(1, p^{−l}/(1−w)). The stage costs 0, because at
  the first prime only pure moduli occur.

**Stage bound.** Let N_l(y) be the number of m | L_{<p} with y ≡ a_{mp^l} (mod m).
- Killing c children kills at least min(c, #active children) classes, so the surviving active
  classes at a node v number at most (A_v − c)_+ (if v has fewer than c active children, all are
  killed). Zero-mass nodes inherited from earlier levels are harmless.
- Also Σ_v (A_v − c)_+ ≤ (Σ_v A_v − c)_+ for A_v ≥ 0, and Σ_v A_v ≤ N_l.
- So P(stage p covers at level l) ≤ M_p(l)·E(N_l − c_{p,l})_+.

**Comparison.** Let f be convex and nondecreasing. Let m range over all m | L_{<p}, including
m = 1 (hence D ≥ 1), and allow at most r classes per modulus, possibly coinciding (padding
absent slots with arbitrary classes only raises N). The hypothesis is stated for any prefix
measure whose conditional stage masses satisfy the M_q bounds. Then
E f(N) ≤ E f(r·D), where D = ∏_{q<p}(1 + T_q), the T_q are independent, and P(T_q ≥ j) = M_q(j).
- *Proof*, by induction on the last prime q. Condition on y′ = x_{<q}. The level-j classes are
  classes mod q^j of conditional mass ≤ M_q(j).
- The comonotonic upper bound in convex order (Meilijson–Nádas 1979; Dhaene et al. 2002,
  Insurance Math. Econ. 31: for any random vector with marginals F_i and finite means,
  ΣX_i ≤_cx ΣF_i^{−1}(U); the theorem number was not checked against the text, which was not
  accessible on 2026-12-03, see `../LITERATURE-pass8.md`. The Lean proofs `multi_stage` and
  `convex_comparison_real` prove the Comparison directly, without this theorem)
  gives Σ indicators ≤_cx Σ 1[U ≤ π′_i] with π′_i ≤ M_q(j_i) the conditional masses. Raising
  π′_i to M_q(j_i) is a pointwise increase, so the bound holds in increasing convex order.
- Because M_q is nonincreasing, Σ 1[U ≤ M_q(j_i)] = Σ_{j≤T} N_j(y′) with P(T ≥ j) = M_q(j).
  The law of T does not depend on y′, so T can be taken independent of y′.
- For fixed T = t, Σ_{j≤t} N_j counts r(t+1) classes per modulus of L_{<q}. Apply the
  induction hypothesis. ∎

**Conclusion.** P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no
covering of ℤ/L. The DLLY-δ stages of `../adaptive` are NOT used, because their weighted
comparison was not re-proved here.

**Profile reduction.** Let q_i be the i-th smallest prime of an odd Q, and e_i ≥ 1 its exponent
(the profile e is in prime order, not sorted; `check.py` enumerates profiles in every order).
Then q_i ≥ p_i, the i-th odd prime.
- For componentwise-ordered valid (nonincreasing) survival vectors M_q, T_q is stochastically
  ordered, so D and V are monotone; the tree and cond bounds decrease in q. So
  V(Q) ≤ V_formal(e), computed with slot primes p_i and Q's exponent profile e.
- Also Q ≥ N_e := ∏ p_i^{e_i}, and σ(Q)/Q ≤ σ(N_e)/N_e.
- So it suffices to certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e.

## Results

| X | abundant profiles | certified | max V |
|---|---|---|---|
| 10¹⁰ | 2,485 | all | 8509/8640 ≈ 0.98484 |
| 10¹³ | 15,135 | all | 319264/324135 ≈ 0.98497 |
| 121,750,145,141,624 | 27,887 | all | 66019241791/66284064000 ≈ 0.99600 |
| 10¹⁵ | 46,117 | 46,084 (33 fail) | — |

The search stops optimising once V < 0.985.

**First failure.** N_e = 121,750,145,141,625 = 3⁵·5³·7³·11²·13·17·19·23, with V ≈ 1.0043
after coordinate descent. A better optimiser might certify it.

**Goal 1.** L = 9,704,539,845 = 3²·5·7·…·29 has V = 118297/283140 ≈ 0.4178. The schemes are
cond at 3, then caps 2, 3, 4, 6, 8, 8, 12, 16. Lemma A alone gives 1.144 and fails [numerical, unchecked].

**Goals 2–3** (ω ≥ 9, 45 | Q sweeps) are subsumed: the profile sweep needs neither hypothesis.

**Sanity.**
- `even_sanity.py`: exhaustive schemes on even L that do have coverings (12, 24, 36, 48, 60, 72,
  120, 144) all give min V ≥ 1. L = 12 gives exactly 1.
- `../adaptive/sim.py 3^3 5^2 7 200`: the adversarial covered mass, 0.118, stays below the
  bound of 0.301.

## Certificates (sha256)

- `cert_9704539845.json`: 1307b31e91d296165c190ae12bb9a433f496adb0d90efe55d07bdb29f67ab6af
- `bulk/certs_all_1e10.json`: b0bac72715d2ffedeaa55b126b8d223e77b79e836cb506500dd98cc1090bd4f7
- `bulk/certs_all_1e13.json`: c5bf6da883edffa533f9fb740e3a02f96ebfdc9e5a24469c358830b1a3f3eff8
- `bulk/certs_all_floor.json` (X = 121750145141624):
  ba6d3f004b0690745a7a11e465345ea261620a967683b718339477866d5386b3. **Committed** as
  `certs_all_floor.json.xz` (384 KB, xz; it decompresses to the file with this hash), so OC6 can
  be checked from the repo without the 25-minute regeneration.

## Reproduce (in this folder)

**Search.**
- `python search.py 1e10 all` (2 s).
- `python search.py 1e13 all` (4.5 min).
- `python -u search.py 1e15 all` (about 25 min). Then run `python cut.py bulk/certs_all_1e15.json 121750145141624 bulk/certs_all_floor.json`.

**Check.** `check.py` is the independent checker. It shares no code with `search.py`: it has its
own primes, exact Fractions and its own profile enumeration. It checks that V equals the
claimed value and V < 1 for every entry, and that every abundant profile with N_e ≤ X is dominated by an
entry.
X and the mode are given on the command line and must equal those in the file; a mismatch
fails. All checks are explicit (`raise`), not `assert`, so they also run under `python -O`.
- **OC6:** `python check.py certs_all_floor.json.xz 121750145141624 all`: 27,887 entries, max V = 66019241791/66284064000, 0 uncovered, OK (about 12 min).
- `python check.py bulk/certs_all_1e13.json 1e13 all` (4.5 min) prints OK.
- `python check.py cert_9704539845.json 0 single` prints OK. This certificate has X = 0 and mode
  `single`, so it checks **the value only** (V = 118297/283140 < 1 for L = 9704539845); no
  profile coverage is claimed and "uncovered = 0" is automatic.
- `python even_sanity.py`.

## Review (pass 6, 2026-12-01)

An independent adversarial reviewer (fresh subagent, saw only this file and the code) found **no
error** (verdict PASS). Its scripts are in `../review6/`: they rebuild the measure exactly on ℤ/L
from this statement, and on ~1,500 random and hill-climbed assignments (odd L up to 3²·5·7·11, and
even L) found 0 violations of covered ≤ V, of the stage bound, or of E(N−c)_+ ≤ E(D−c)_+. On genuine
coverings of 12, 24, 36, 48, 60 and 72 every scheme gives V ≥ 1. It recomputed V for the goal-1
certificate and five floor entries (including the worst) exactly.

Three presentation gaps it raised, now stated explicitly:
1. *Increasing convex order.* The comonotone bound is for exact marginals. With marginals only
   bounded above (P ≤ π) the quantile functions are dominated pointwise, so the bound holds in
   increasing convex order, which is all that is used (f nondecreasing and convex). The levels
   are ordered so that π_j = M_q(j) is nonincreasing.
2. *Longer certificates.* `check.py` accepts a certificate profile that dominates the target
   profile and may be longer. This is sound: a covering with lcm Q is also a covering of ℤ/Q′ for
   Q′ = Q·(fresh larger primes) with raised exponents, and the i-th prime of Q′ is still ≥ p_i.
3. *Caps.* At each node the cap satisfies c_{p,l} ≤ p − 1 and applies to active and inactive
   children alike. Which active children are killed is arbitrary; the bound needs only that
   min(c, #active children) of them are killed.

## Review (pass 7, 2026-12-01): two independent reviewers

The `/review` protocol (two fresh subagents, seeing only this file and `check.py`/`search.py`,
not the journal or `review6/`) was run on Lemma B′ and the profile reduction. **Both: PASS with
gaps; no BLOCKER or FIX findings.** Their MINOR presentation points (m = 1 included, coinciding
classes, the exact convex-order theorem, the cond union bound, the meaning of "profile", the
monotonicity statement, the garbled checker sentence, an unchecked sanity figure) are fixed above.
- Reviewer A (`../review7a/`, `python run.py <L> <seed>`): rebuilt the measure on ℤ/L for
  L = 315, 675, 1155, 1575, 2025, 3465; about 150 random schemes, hill-climbed classes: 0
  violations of covered ≤ V, often with equality (the bound is sharp).
- Reviewer B (`../review7b/`): reconstructed the proof from the statement before reading it;
  three kill policies on 17 odd L up to 4725, L without 3, out-of-order exponents, caps up to
  p−1: 0 violations (`python run.py <L> <seed> <iters> <hc>`, `python tight.py 315 1 4 60`);
  direct test of the comparison (`python cmp.py 315 1 20 40`, ratio ≤ 1.0); 3,000 random real
  prime sequences with V_real ≤ V_formal (`python prof.py`); re-ran `check.py` on
  `bulk/certs_all_floor.json` and `cert_9704539845.json`: OK, hashes match.

## Dependencies

1. Lemma B′ and the profile reduction: [own argument, reviewed 2026-12-01] (two independent
   reviewer subagents, above; earlier one adversarial check in pass 6). Not yet Lean, except **Comparison**
   for stop-loss `f(z) = (z − c)_+`, `c ≥ 0`: the one-step bound
   (`OddCoveringComparison.one_step` in `halfline_lt/Proofs/OddCoveringComparison.lean`, [Lean]) and
   the multi-stage induction `E(N − c)_+ ≤ E(r·D − c)_+`
   (`OddCoveringMultiStage.multi_stage` in `halfline_lt/Proofs/OddCoveringMultiStage.lean`, [Lean]); and the arithmetic half of the **Profile reduction**, q_i ≥ p_i, Q ≥ N_e, σ(Q)/Q ≤ σ(N_e)/N_e and the abundant-profile implication (`OddCoveringProfile.oddPrime_le`, `profileN_le`, `sigma_ratio_le`, `profile_reduction` in `halfline_lt/Proofs/OddCoveringProfile.lean`, [Lean]); and, at one prime and conditional on the prefix, the tree **Measure** (every class mod p^l has mass ≤ M_p(l), `OddCoveringStage.class_mass_le`, [Lean]) and the **Stage bound** P(stage covers at level l | y) ≤ M_p(l)·(N_l(y) − c_{p,l})_+ (`OddCoveringStage.stage_bound` in `halfline_lt/Proofs/OddCoveringStage.lean`, [Lean]); and the **cond** first stage: with w = Σ_{l=1}^{e} p^{−l} < 1 (< 1/2 for p ≥ 3), the uniform measure on the complement of the pure classes is a probability, gives the pure classes mass 0, and gives every class mod p^l mass ≤ min(1, p^{−l}/(1 − w)) (`OddCoveringCond.cond_mass_le`, `condK_sum`, `condK_pure`, `wcond_lt_half` in `halfline_lt/Proofs/OddCoveringCond.lean`, [Lean], 2026-12-02); and **Comparison** for every convex nondecreasing f, E f(N) ≤ E f(r·D), when every stage kernel of the prefix measure is a probability and M_q(0) = 1 (`OddCoveringConvex.convex_comparison_real`, and `convex_comparison` for f on ℕ, in `halfline_lt/Proofs/OddCoveringConvex.lean`, [Lean], 2026-12-02); and the monotonicity steps of the **Profile reduction**: for componentwise-ordered valid survival vectors, E(r·D − c)_+ and V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+ are nondecreasing (`OddCoveringMonotone.rhs_mono_M`, `Vsum_mono`), and the tree and cond bounds are nonincreasing in the prime (`Mval_anti`, `condM_anti` in `halfline_lt/Proofs/OddCoveringMonotone.lean`, [Lean], 2026-12-02); and the **Conclusion** in the abstract stage model, P(covered) ≤ V and V < 1 ⇒ an uncovered point (`OddCoveringConclusion.conclusion`, `no_covering`, [Lean]), instantiated with the tree measure at every prime on the base-q digit model (`OddCoveringTree.tree_no_covering`, [Lean], 2026-12-02); and with the **cond** measure at the first prime (uniform on the complement of the pure classes, transported to digit vectors by their base-q value; pure classes get mass 0, so with caps 1 the first slot contributes 0): V < 1 ⇒ an uncovered digit vector (`OddCoveringCondStage.cond_no_covering`, `cond_no_covering_three`, `cond_slot_zero`, [Lean], 2026-12-03); and the link to ℤ by CRT and base-q digits: for distinct primes q_k, V < 1 ⇒ some integer lies in no class r_i mod d_i of a finite family with distinct moduli 1 < d_i | ∏ q_k^{e_k} (`OddCoveringInt.tree_int_no_covering`, `cond_int_no_covering`, [Lean], 2026-12-03); and the assembly of the profile reduction: for odd primes q_0 < … < q_{n−1}, V(Q) ≤ V_formal(e) computed with the slot primes p_i (`OddCoveringAssembly.tree_V_le`, `cond_V_le`, [Lean]), so V_formal(e) < 1 ⇒ no covering of ℤ by classes with distinct moduli 1 < d | Q = ∏ q_i^{e_i} (`OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`, [Lean]); and the density step used to restrict to abundant profiles: a covering of ℤ by classes with distinct moduli 1 < d | Q forces σ(Q) ≥ 2Q (`OddCoveringDensity.covering_sigma`, and with the profile reduction `covering_profile`, [Lean], 2026-12-03). The key step is the induction with r classes
   per modulus, together with the comonotone bound applied conditionally on the prefix.
2. Nothing from DLLY, Schroeder or Gokalp is used.

Reproduce the review: in `../review6/`, `python falsify.py 0 15`, `python run2.py 1 200`,
`python adversary.py 2 300`, `python adv_compare.py 5 150`, `python even_cov.py 3`, `python spot.py`.
