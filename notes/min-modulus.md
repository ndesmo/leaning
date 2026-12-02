# NOTES: minimum modulus for valid residue sets (Fonollosa, Conjecture 1)

Problem P3 of `PROBLEMS.md`, issue #86 (part of #23). Slug `min-modulus`.

Labels: [Lean], [Lean | hyp: …], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref],
[numerical ± err], [conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

Reference: **[Fon26]** José A. R. Fonollosa, "Minimum modulus for the unique multiset-sum
problem", arXiv:2607.08366, v1 9 Jul 2026, v2 14 Jul 2026 (no v3 as of 2026-11-27), math.CO,
8 pages, unrefereed. https://arxiv.org/abs/2607.08366 (read: abs page and HTML v2).

## Statement

Fix n ≥ 2. A = {a_0 < … < a_{n−1}} ⊆ ℤ_N, p := Σ a_i mod N. A is **valid mod N** if the only
k ∈ ℤ_{≥0}^n with Σ k_i = n and Σ k_i a_i ≡ p (mod N) is k = (1, …, 1).

**Target, Conjecture 1 of [Fon26] (§1):** "For every n ≥ 2 and every N < 2^n − 2^floor(log_2 n),
no set of n residues is valid mod N;" [conjecture] [preprint: Fon26, Conj. 1]

The bound is attained: {2^k − 1 : 0 ≤ k ≤ n−1} is valid mod 2^n − 2^⌊log₂ n⌋
[preprint: Fon26, Thm A; author's Lean proof `nmin_eq` in jarfo/min-modulus, not re-checked here].
So Conjecture 1 says the least valid modulus over all n-sets is exactly 2^n − 2^⌊log₂ n⌋:
2, 6, 12, 28, 60, 124, 248, 504, … for n = 2, 3, 4, … .

**Note on the sub-issue.** For n = 8 the bound is 2^8 − 2^3 = **248**, not 252 (252 = 2^8 − 2^2).
Issue #87 was retargeted from N < 252 to N < 248 (2026-11-27): {2^k − 1 : k < 8} is valid
mod 248 (N3 below), so "no valid set for N < 252" is false.
[numerical, exact; and arithmetic]

### Significance (2026-12-02, #165)

**Why it matters:** to Fonollosa, who posed Conjecture 1 in [Fon26] and certified it only for
n ≤ 7, and to the formal-conjectures project, which lists `min_modulus` as open. A proof would
give the least valid modulus, 2^n − 2^⌊log₂ n⌋, exactly for every n. The problem is crowded:
N ≥ 2^{n−1} (Inal), n ≤ 6 in Lean and a slightly better bound (Sun16z, 2026-11-27) were posted by
others (not re-checked here; L3, L4). Every bound known to us, ours included (T2, R1), is 2^{n−1} plus lower-order terms, and
(ℤ/2)^{n−1} carries a valid family (A1), so a method must use cyclicity or odd order to get past
2^{n−1}.

**Significant result:** Conjecture 1 for all n, or a lower bound c·2^{n−1} with a constant c > 1
for all large n (for cyclic ℤ_N, or for odd |G|): the first constant-factor step past the 2^{n−1}
barrier. Additive gains (2^{n−1} + O(n)), certificates for one more n (n = 8 in Lean, n = 9 by
search), or solver bounds for n = 5, 6 only are special cases.

**Stop when:** Conjecture 1 or a c·2^{n−1} (c > 1) bound is proved, here or elsewhere; or two
consecutive units on the general bound (an attack or an explorer pass) end without a c·2^{n−1}
bound for any infinite set of n. Then park the problem with the best next idea recorded on #23,
and do not open more single-n certificates or additive refinements.

## Setting

- Translation invariance: replacing A by A + t shifts both sides by n·t, so WLOG 0 ∈ A; scaling by
  a unit of ℤ_N also preserves validity. [own argument, reviewed 2026-11-27 (one line each)]
- [Fon26] Lemma 1 (§3), quoted: "A is valid mod N if and only if no balanced c has N | V(c)."
  Here c = k − (1, …, 1), "balanced" means c_i ≥ −1, Σ c_i = 0, c ≠ 0, and (for a_i = 2^i − 1)
  V(c) := Σ c_i 2^i. [preprint: Fon26, Lemma 1] (as relayed; see Literature caveat)

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| Conjecture 1 (all n ≥ 2) | [conjecture] [preprint: Fon26, Conj. 1] | Statement |
| {2^k − 1} is valid mod 2^n − 2^⌊log₂ n⌋ and invalid mod every smaller N' ≥ 2 | [preprint: Fon26, Thms A, B]; Lean proof by the author (jarfo/min-modulus), not re-checked here | L1 |
| Conjecture 1 holds for n ≤ 7 | [preprint: Fon26, §7, CP-SAT infeasibility certificates] (certificates not re-checked here) | L1 |
| No counterexample for n ≤ 13 | [preprint: Fon26, §7, solver and GPU search, not a certificate] | L1 |
| Every valid n-family in a finite abelian group G has \|G\| ≥ 2^{n−1}; hence N ≥ 2^{n−1} | [preprint: Inal, OSF 10.17605/OSF.IO/C58Q9] (not accessed; reported by jarfo/min-modulus, Sun16z/min-modulus-gap and vasilyshablov/Special_Project, each with a Lean proof, none re-checked here) | L3 |
| Conjecture 1 for n = 3, 4, 5 (kernel) and n = 6 (`native_decide`); N ≥ 2^{n−1} + 2^{n−1}/(72(n−1)√((n−1)ln n)) for n ≥ 3 | [preprint: Sun16z/min-modulus-gap README, Zenodo 10.5281/zenodo.24586140] (Lean per the README, 2026-11-27; not re-checked here) | L4 |
| Least valid modulus over all n-sets is 2, 6, 12, 28 for n = 2, 3, 4, 5 (matches conjecture) | [numerical, exact exhaustive search; Python, not Lean] | N1 |
| {2^k − 1} has least valid modulus 2^n − 2^⌊log₂ n⌋ for 2 ≤ n ≤ 9 | [numerical, exact; Python] | N2 |
| Issue #87's bound 252 should be 248 | [numerical, exact] + arithmetic | Statement |
| Conjecture 1 not found resolved for n ≥ 8 in the works searched | [conjecture]; literature search, scope as recorded | Literature, Verdict |
| Validity is invariant under translation and under scaling by a unit of ℤ_N | [own argument, reviewed 2026-11-27] | Setting |
| [Fon26] Lemma 1: A valid mod N iff no balanced c has N \| V(c) | [preprint: Fon26, Lemma 1] (as relayed) | Setting |
| formal-conjectures `min_modulus` matches [Fon26] Conjecture 1 (no mismatch of substance) | [own argument, unreviewed] | L2 |
| {2^k − 1 : k < 8} is valid mod 248 | [numerical, exact] | N3 |
| n = 8: no valid 8-set mod N for 8 ≤ N ≤ 247; valid sets exist mod 248 (least valid modulus 248) | [numerical, exact exhaustive search; Rust, not Lean]; symmetry reduction [own argument, reviewed 2026-11-28] | N4 |
| Least valid modulus over all n-sets is 60, 124 for n = 6, 7 | [numerical, exact exhaustive search; Rust, not Lean] | N4 |
| {0, e_1, …, e_{n−1}} is valid in (ℤ/2)^{n−1}; so arguments using only "finite abelian group", including every D-difference family, give at most 2^{n−1} | [own argument, reviewed 2026-11-28]; brute force n = 3..7 [numerical, exact] | A1 |
| Lifting: valid (n−1)-family in G ⇒ valid n-family in ℤ/2 × G | [own argument, reviewed 2026-11-28] | A2 |
| ℤ/2 × ℤ_M, M = 2^{n−1} − 2^{⌊log₂(n−1)⌋}, carries a valid n-family; its order is < 2^n − 2^{⌊log₂ n⌋} unless n is a power of 2 (equal if it is), so for n not a power of 2 Conjecture 1's order bound has no analogue for these non-cyclic groups | [own argument, reviewed 2026-11-28], conditional on [preprint: Fon26, Thm A] for n ≥ 8; brute force n = 3..7 [numerical, exact] | A2′ |
| Least order of an abelian group with a valid n-family: 4, 8, 16 (n = 3, 4, 5); next orders 6, 12, 24 | [numerical, exact exhaustive search over orders ≤ 31; Python], reviewed 2026-11-28; subfamily pruning [own argument, reviewed 2026-11-28 (reviewer-loop, PR #116)] | A3 |
| No bound beating L4 found (negative result); the gap as stated | [own argument, unreviewed] | Attack on #88 |
| T1: in a valid family, g_a − g_b = g_c − g_d only for equal or reversed 2-torsion pairs; so k := #{2g_i} ≥ max(n − \|G[2]\| + 1, ⌈n/\|G[2]\|⌉) | [own argument, reviewed 2026-11-28]; difference lemma and k ≥ n − \|G[2]\| + 1 [Lean] (`MinModulusR1.ValidFamily.diff_eq`, `MinModulusR1.card_le_card_two_mul_add`); k ≥ ⌈n/\|G[2]\|⌉ not in Lean | Attack on #23 |
| T2: \|G\| ≥ 2^{n−1} + k − 1; so N ≥ 2^{n−1} + n − 1 (N odd), N ≥ 2^{n−1} + n − 2 (N even), and \|G\| ≥ 2^{n−1} + n − 1 for odd \|G\| | [own argument, reviewed 2026-11-28 (single /review reviewer; re-derived by reviewer-loop, PR #130)]; odd-N case also claimed in L3 (s66lem, not re-checked); disjointness and count checked on all valid families in the groups listed, n = 3..5 [numerical, exact] | Attack on #23 |
| T2 exceeds L4's claimed bound for 4 ≤ n ≤ 17 (all N) and is below it from n = 19 | [own argument, unreviewed], L4 not re-checked | Attack on #23 |
| T3: for odd \|G\|, any F ⊆ L with F − F ⊆ {0} ∪ ⋃ 2^a D gives \|G\| ≥ \|F\|; largest such F in the boxes searched: 7, 15, 25 for n = 3, 4, 5 | [own argument, unreviewed]; [numerical, exact within each box] | Attack on #23 |
| T4: for n = 3, 4, 5 no group with \|G[2]\| ≤ 2 of order below 6, 12, 28 has a valid n-family; least odd orders 7, 15, 31 | [numerical, exact exhaustive search; Python, not Lean] | Attack on #23 |
| Odd-order G with a valid n-family has \|G\| ≥ 2^n − 1 | [conjecture], numerical evidence n ≤ 7 (all odd groups) and cyclic n = 8 (U3; partly uncommitted scripts) | Attack on #23, T4 |
| No c·2^{n−1} (c > 1) bound for cyclic or \|G[2]\| ≤ 2 groups found (negative result); refined gap as stated | [own argument, unreviewed] | Attack on #23 |
| R0: c ∈ S iff c/2^ν ∈ D (2^ν the 2-part of gcd c); class structure of dyadic families mod 2L; at most one point per class mod 3L, so \|F\| ≤ 3^{n−1} | [own argument, reviewed 2026-11-29 (single /review reviewer)] | Attack on #129 |
| R1: for n ≥ 4 and any finite abelian G, \|G\| ≥ 2^{n−1} + 2(k − 1), so \|G\| ≥ 2^{n−1} + 2·max(n − \|G[2]\|, ⌈n/\|G[2]\|⌉ − 1); N ≥ 2^{n−1} + 2n − 2 (N odd), N ≥ 2^{n−1} + 2n − 4 (N even) | [own argument, reviewed 2026-11-29 (single /review reviewer)]; [Lean] for \|G\| ≥ 2^{n−1} + 2(k − 1) (`MinModulusR1.r1_card`) and the N odd / N even bounds (`MinModulusR1.min_modulus_r1`); the max(…) form is not Lean (its ⌈n/\|G[2]\|⌉ − 1 part needs the Count's second bound); equality \|val(X ∪ Y ∪ Z)\| = 2^{n−1} + 2(k − 1) checked on all valid families in the groups listed, n = 4, 5 [numerical, exact; Python] | Attack on #129 |
| Conjecture 1 for n = 4 from T1, T2 and R1 (N ≥ 14 odd, N ≥ 12 even) | [own argument, reviewed 2026-11-29 (single /review reviewer)] (already known: [Fon26] §7, L4) | Attack on #129 |
| R1's term 2n − 4 exceeds L4's claimed t_n for 4 ≤ n ≤ 19 and is below it from n = 20 | [own argument, reviewed 2026-11-29 (single /review reviewer)], L4 not re-checked | Attack on #129 |
| R2: in boxes (n = 4, 5, B = 4; n = 6, B = 3) the points compatible with a whole anchor set are exactly Y ∪ Z, so dyadic families containing it stop at 2^{n−1} + 2(n − 1) | [numerical, exact within each box; Python] | Attack on #129 |
| R3: largest dyadic family for n = 5 is 25 in boxes B = 4, 5, 6, 8 (scales up to 16) | [numerical, exact within each box; Python] | Attack on #129 |
| No c·2^{n−1} (c > 1) bound found for odd \|G\| or even N (negative result); gap after #129 as stated | [own argument, unreviewed] | Attack on #129 |
| U1: for a valid family, \|G\| ≥ (Σf)²/(R_f(0) + M), M a max-weight symmetric W (W − W missing S for odd \|G\|; missing D plus a 2-torsion condition for \|G[2]\| ≤ 2) | [own argument, reviewed 2026-11-30]; the coset bound \|G\| Σ_{w∈K} R_f(w) ≥ (Σf)² and the constraints on K [Lean: `collision_bound`, `kernel_disjoint_S`, `kernel_disjoint_D`, `kernel_two_torsion`]; the step to max-weight W is on paper | Attack on #171 |
| U2: U1 on T_n gives odd \|G\| ≥ 28 (n = 5), ≥ 54 (n = 6); \|G\| ≥ 23, ≥ 44 (n = 5, 6) for \|G[2]\| ≤ 2 | [numerical; solver optimum except n = 6 odd (CP-SAT proven upper bound at 400 s, not optimal); CP-SAT/networkx, not an independently checked certificate; script not committed] | Attack on #171 |
| U3: odd-order conjecture holds for n ≤ 7 (all odd-order groups; n ≤ 5 by T4) and for cyclic groups at n = 8 | [numerical, exact exhaustive search; cyclic: search.rs (Rust), output not committed; non-cyclic: uncommitted DFS script; not Lean]; small orders excluded by R1 [Lean] with k = n [own argument, reviewed 2026-11-28] | Attack on #171 |
| No c·2^{n−1} (c > 1) bound for all n (negative result); gap after #171 as stated | [own argument, unreviewed] | Attack on #171 |

## Literature (2026-11-27)

Caveat: the fetch agent could quote at most 125 characters per passage from the arXiv HTML, so
long statements of [Fon26] below are verbatim fragments, joined as the agent relayed them. The
definition is cross-checked against the formal-conjectures Lean text (L2), which is quoted in full.
Spot-check of Fon26 §6 against the HTML directly: not done.

**L1. [Fon26].**
- Abstract: "Fix n >= 2. A set A = {a_0 < a_1 < ... < a_{n-1}} of n residues in Z_N is "valid
  mod N" if the all-ones multiset is the only size-n multiset drawn from A whose sum is
  p := sum_i a_i (mod N)." Also: "We conjecture that no size-n residue set admits a smaller valid
  modulus."
- §2 Definition: "A is valid mod N if the only k ≥ 0 with sum_i k_i = n and sum_i k_i a_i ≡ p
  (mod N) is k = (1,1,...,1)." (relayed as condensed from a display) Multisets: "A size-n multiset
  with elements from A is encoded by its multiplicity vector k = (k_0,...,k_{n-1}) ∈ Z_{≥0}^n with
  sum_i k_i = n."
- Conjecture 1 (§1): "For every n ≥ 2 and every N < 2^n − 2^floor(log_2 n), no set of n residues
  is valid mod N;" … "that is, the super-increasing set attains the least valid modulus over all
  size-n sets."
- Theorem A (§5, upper bound): A = {2^k − 1 : 0 ≤ k ≤ n−1}, m := ⌊log₂ n⌋, is valid mod
  N = 2^n − 2^m for every n ≥ 2. Key step, Lemma 4: "Let 0 ≤ t ≤ n−1 and N_t := 2^n − 2^t. Then
  for every M ≥ 0, s_min(M+N_t) ≥ s_min(M)+1." Lemma 3: "s_min(M) = floor(M/2^{n−1}) +
  popcount(M mod 2^{n−1})" (s_min = least number of coins 2^0, …, 2^{n−1} summing to M).
- Theorem B (§6, the fixed set only): "For every n ≥ 2 and every 2 ≤ N' < 2^n − 2^m, the
  super-increasing set is invalid mod N'." Via Proposition 1: "For an integer V ≠ 0 there is a
  balanced c with V(c) = V if and only if," with M := V + (2^n − 1), "n ≤ M and s_min(M) ≤ n."
  Lemma 2: "No balanced c has V(c) = 0." The paper proves no lower bound for arbitrary sets.
- §1 values: "2, 6, 12, 28, 60, 124, 248, 504, 1016, 2040, 4088, 8184" for n = 2, …, 13.
- §7 computation: "This certifies Conjecture 1 outright for n ≤ 7;" (CP-SAT, A left free, "one
  infeasibility certificate per modulus"); "for n ≤ 13, extensive solver- and GPU-search finds
  valid sets at N = 2^n − 2^m and none below, and every minimal-modulus solution found
  canonicalizes, under translation and unit scaling, to the super-increasing set."
- Open problems (relayed as §8, "Problem 1"; the task brief called this §7): "Global optimality
  (Conjecture 1): prove that no size-n residue set is valid below 2^n − 2^floor(log_2 n)." "Even
  an exponential lower bound N_min ≥ c^n valid for all sets appears to be open." "The case
  analysis of Section 6 uses the binary structure of the fixed set throughout; a set-free argument
  would need a different mechanism." Problem 2: "Is the minimal-modulus solution unique up to
  translation and unit scaling for all n?" Problem 4: whether 2^{n−1} is the least order over all
  finite abelian groups "is open"; Proposition 2: "If g_0,…,g_{n−1} ∈ (Z_2)^k have unique multiset
  sums, then k ≥ n−1." Cited group bound: "(2n choose n)/2^n ∼ 2^n/sqrt(pi n)" from the companion
  paper arXiv:2607.09949 (not fetched).
- Motivation: "Since the cost is governed by N, one wants the smallest modulus for which some
  exponent set has this property." (computing the permanent by a size-N transform)

**L2. formal-conjectures** `FormalConjectures/Arxiv/2607.08366/MinModulus.lean` (read via the
GitHub API 2026-11-27; last commit d9f6ffa8, 2026-10-29). Definition and target, verbatim:

```lean
def IsValidMod (A : Finset (ZMod N)) : Prop :=
  ∀ m : ZMod N → ℕ, ∑ a ∈ A, m a = #A → ∑ a ∈ A, (m a : ZMod N) * a = ∑ a ∈ A, a →
    ∀ a ∈ A, m a = 1

def minModulus (n : ℕ) : ℕ := 2 ^ n - 2 ^ (Nat.log 2 n)

@[category research open, question, AMS 11]
theorem min_modulus :
    ∀ n N : ℕ, 2 ≤ n → 0 < N → N < minModulus n →
      ∀ A : Finset (ZMod N), #A = n → ¬ IsValidMod A := by
  sorry
```

Theorem A is there as `exists_isValidMod_minModulus`, tagged `research solved` with a
`formal_proof` link to jarfo/min-modulus. Mismatch check against [Fon26]: none of substance.
The Lean adds `0 < N` (the file explains that `ZMod 0 = ℤ` would make `{1, 2}` valid); for N < n
there is no n-element Finset, so those N are vacuous in both; `Nat.log 2 n` = ⌊log₂ n⌋; a
multiplicity function on ZMod N restricted to A is the paper's vector k.
[own argument, unreviewed]

**L3. Inal, OSF preprint 10.17605/OSF.IO/C58Q9 (Jul 2026)**, not accessed. As reported by
jarfo/min-modulus (README, `MinModulus/AbelianMin.lean`, commits 2026-07-22/24) and by
vasilyshablov/Special_Project (README, 2026-10-09): |G| ≥ 2^{n−1} for every finite abelian G
carrying a valid n-family, equality iff G ≅ (ℤ/2)^{n−1}. This answers [Fon26] Problem 4 and gives
N ≥ 2^{n−1} for cyclic G. 2^{n−1} ≥ (√2)^n for n ≥ 2, so if Inal's bound holds (not re-checked
here), the §8 remark that an exponential lower bound "appears to be open" is out of date. Vasilyshablov's README gives a one-paragraph proof
("anchor argument": for fixed j the 2^{n−1} elements t + Σ_{i∈S}(g_j − g_i), S ⊆ [n]∖{j}, are
pairwise distinct). s66lem/conjectures (README 2026-11-25) claims the same plus
N ≥ 2^{n−1} + ⌈n/gcd(2, N)⌉ − 1. [none re-checked here]

**L4. Sun16z/min-modulus-gap** (created 2026-11-27 10:21 UTC, pushed 12:59 UTC; Zenodo
10.5281/zenodo.24586140; AI-assisted, per its README). Claims, Lean-checked per the README, none
re-checked here: for n ≥ 3 and valid A ⊆ ℤ_N, N ≥ 2^{n−1} + 2^{n−1}/(72(n−1)√((n−1) ln n));
Conjecture 1 for n = 3, 4 (conceptual), n = 5 (`decide +kernel`, 47,081 cases at N = 24..27),
n = 6 (`native_decide`, N = 42..59). Its README: "It does **not** resolve the full Conjecture 1".
formal-conjectures issue #8415 and PR #8416 (both opened 2026-11-27, open) propose adding the
n = 3, 4 and lower-bound variants.

**L5. Others seen.** Kuberwastaken/c5-k4 (2026-08-14): bounded search, "NO COUNTEREXAMPLE". Many
mirrors/audits of the formal-conjectures file (BoltonBailey, tadamcz, LeanPool, competemath, …);
not read.

**Search scope (2026-11-27).** arXiv abs page of 2607.08366 (versions); arXiv HTML v2 full text;
web search "unique multiset-sum" minimum modulus Fonollosa (found only the paper and unrelated
unique-sums papers); GitHub API: formal-conjectures file, its commit history, issues/PRs matching
"2607.08366" and "MinModulus"; `gh search repos min-modulus`; `gh search code 2607.08366` (first
30 hits); READMEs of jarfo/min-modulus (commit list), Sun16z/min-modulus-gap,
s66lem/conjectures, vasilyshablov/Special_Project, Kuberwastaken/c5-k4.
Not accessed: Inal's OSF preprint; companion arXiv:2607.09949; v1 of [Fon26]; Semantic
Scholar/Google Scholar citation lists; MathOverflow.

**Verdict.** No resolution of Conjecture 1 for n ≥ 8 found in the works searched (scope above)
(n ≤ 7 by the paper's CP-SAT certificates; n ≤ 6 also by third-party Lean). Claimed general lower
bound (L3, L4, not re-checked): 2^{n−1}(1 + o(1)), about half the conjecture. The area is crowded:
several groups have posted related work (L3–L5), one on 2026-11-27 itself. Sub-issue #88 (general lower bound) overlaps L3/L4 directly;
any bound we prove must beat 2^{n−1} + 2^{n−1}/(72(n−1)√((n−1) ln n)) to be worth stating.
Novelty of anything we prove is at most "not found in the works searched".

## Numerics

Script `search/min-modulus/minmod.py` (run `python -I minmod.py 5`, about 1 s). Exhaustive over
sets containing 0 (translation, Setting) and all multiplicity vectors.

- **N1.** Least N for which some n-set is valid mod N: n = 2: 2; n = 3: 6; n = 4: 12; n = 5: 28.
  All equal 2^n − 2^⌊log₂ n⌋; the first valid set found (lexicographic) is {0, 1, 3, …, 2^{n−1}−1}.
  [numerical, exact]
- **N2.** For A = {2^k − 1}, the least N at which A mod N has n distinct elements and is valid is
  2^n − 2^⌊log₂ n⌋ for every 2 ≤ n ≤ 9. Agrees with [Fon26] Thms A and B. [numerical, exact]
- **N3.** In particular {2^k − 1 : k < 8} is valid mod 248 (N2 at n = 8). Whether it stays valid at
  249–251 was not checked, but validity at 248 already shows the conjecture's threshold is 248.
  [numerical, exact]
- Scale for n = 8: naive enumeration has C(247, 7) ≈ 1.0·10^13 sets per modulus; N4 below
  uses unit-scaling symmetry and prefix pruning instead.
- **N4. Exhaustive search for n = 8 (issue #87).** Program `search/min-modulus/search.rs` (Rust,
  std only; no C compiler was available), output in `search/min-modulus/n8_results.txt`.
  **Result: for every N with 8 ≤ N ≤ 247 no 8-subset of ℤ_N is valid; at N = 248 valid sets
  exist** (e.g. {0, 1, 5, 21, 83, 85, 93, 125}, also checked by brute force; and {2^k − 1}, N3).
  So the least valid modulus for n = 8 is 248 = 2^8 − 2^3, as Conjecture 1 predicts.
  [numerical, exact exhaustive search; Rust, not Lean]
  - *Test.* Validity in the form of [Fon26] Lemma 1: no nonzero c, c_i ≥ −1, Σ c_i = 0, with
    Σ c_i a_i ≡ 0. A balanced c supported on some of the chosen elements is a balanced c of every
    superset, so elements are added in increasing order and a branch is cut as soon as the chosen
    prefix fails. For a prefix the program keeps, for each s, the bitset (N ≤ 256 bits) of values
    Σ c_i a_i over nonzero c ≥ −1 on the prefix with Σ c_i = s (only s ≤ n − j for a j-prefix,
    since each later element adds c_i ≥ −1); adding x is a Horner-type update by rotations. A
    candidate x is rejected iff x lies in the s = 1 set or −t·x lies in the s = −t set for some
    1 ≤ t ≤ j (the new c has c_x = t ≠ 0).
  - *Symmetry.* Translation and unit scaling (Setting). If A is valid, take a difference d with
    least g = gcd(d, N); d = u·g for a unit u of ℤ_N (a standard fact, also checked by the program
    for every N searched), so u^{−1}(A − a_k) is valid, contains 0 and g, and all its differences
    have gcd ≥ g; then a_1 = g. The search runs, for each divisor g of N, over sets
    0 < g < a_2 < … < a_7 < N with every pairwise difference of gcd ≥ g.
    [own argument, unreviewed]
  - *Validation.* (i) The same program gives least valid modulus 2, 6, 12, 28, 60, 124 for
    n = 2, …, 7 (searching every N from n to 2^n), matching N1, [Fon26] §7 and Conjecture 1.
    (ii) The DP test and a brute-force enumeration of all k ≥ 0 with Σ k_i = n agree on 220 000
    random sets (n = 2..8, N near 2^{n−1}..2^n, a quarter of them {2^k − 1} mod N, elements in
    random order; 52 089 valid, 167 911 invalid). The brute force also confirms the N = 248
    example above and {2^k − 1} mod 248 valid, {2^k − 1} mod 247 invalid. (iii) With `VERIFY=1` the full DP update also runs
    on every candidate the quick filter rejects, with an assertion that they agree; this ran for
    n = 8, N = 8..200 with no failure and node counts identical to the main run. An earlier build
    without the quick filter gave identical node counts and no valid set for N = 198..215.
    (iv) Translation-only mode (`plain`, no unit scaling) agrees on the least valid modulus for
    n ≤ 7, and for n = 8 finds no valid set for N = 8..180 and N = 247 (7.6·10^10 and 5.1·10^10 nodes).
  - *Cost.* 4.1·10^10 candidate nodes over N = 8..248, 198 s wall clock on 22 threads (2026-11-27).
  - *Caveats.* A computer search, not a proof or certificate: correctness rests on the program
    (checked as above) and on the symmetry argument. Not Lean.

## Attack ideas

- **#87, n = 8, every N < 248.** The paper's CP-SAT certifies n ≤ 7; L4 does n ≤ 6 in Lean.
  N < 2^7 = 128 is covered by L3's claimed bound; L3's reported equality case (|G| = 2^{n−1} only
  for G ≅ (ℤ/2)^{n−1}) also excludes the cyclic N = 128. L4's additive term is
  128/(72·7·√(7 ln 8)) ≈ 0.07, so it too gives only N ≥ 129. Relying on these claimed, not
  re-checked results (L3 alone suffices), the range to do is 129 ≤ N ≤ 247; unconditionally it is
  8 ≤ N ≤ 247.
  (a) Prefix-pruned search over sorted differences 0 < b_1 < … < b_7 < N, as in L4, with
  witnesses (a second multiplicity vector) per leaf, exported as a certificate that a small
  checker (Lean `decide` on chunks, or a verified checker) re-validates. (b) Reduce by unit
  scaling: WLOG gcd(b_1, N) or a chosen difference is normalised. (c) Use the L3/L4 structure
  (2-torsion quotient reduction) to discard N with a large 2-part first.
  Risk: Sun16z went from n = 5 to n = 6 within hours; n = 7, 8 may follow soon. Check before
  starting.
- **#88, general lower bound.** The anchor argument (L3) gives 2^{n−1} distinct elements; the
  conjecture needs about twice that. Leads: count the anchor sets for two anchors j ≠ j' jointly
  and bound their overlap; use the doubles {2(g_j − g_i)}, which s66lem uses for +n/2; Fourier
  (L4's MGF method). Any result must beat L4 to be worth stating.

## Attack on #88 (MM3, general lower bound), 2026-11-28

**Outcome: negative result plus two structural lemmas.** No bound beating L4 was proved. What is
proved shows that an argument using only "G is a finite abelian group carrying a valid n-family"
cannot give any bound above 2^{n−1} (A1), and that the order bound of Conjecture 1 (a statement
about ℤ_N) has no analogue for the non-cyclic groups ℤ/2 × ℤ_M when n is not a power of 2 (the
orders are equal when n is). The latter is conditional on [preprint: Fon26, Thm A] for n ≥ 8 and
checked by brute force for n = 3..7 (A2′).

Setting. G is a finite abelian group. A family g_0, …, g_{n−1} ∈ G (distinct) is *valid* if no
c ∈ ℤ^n, c ≠ 0, c_i ≥ −1, Σ c_i = 0 has Σ c_i g_i = 0. This is [Fon26] Lemma 1's form. For
G = ℤ_N it matches the Statement. For general G it is the definition as reported for L3. Validity is
invariant under translation in any G (the one-line argument of Setting). Let
L = {c ∈ ℤ^n : Σ c_i = 0} and D = {c ∈ L ∖ {0} : min c ≥ −1 or max c ≤ 1}. Since −D = D, the
family is valid iff the kernel of c ↦ Σ c_i g_i on L misses D.

**A1 (barrier: (ℤ/2)^{n−1}).** For n ≥ 2 the family g_0 = 0, g_i = e_i (1 ≤ i ≤ n−1) in
(ℤ/2)^{n−1} is valid. *Proof.* Σ c_i g_i = 0 forces c_i even for i ≥ 1, and then
c_0 = −Σ_{i≥1} c_i is even too. If min c ≥ −1, every c_i is even and ≥ −1, so c_i ≥ 0, and Σ c_i = 0
gives c = 0. If max c ≤ 1, every c_i ≤ 0, so again c = 0. ∎
[own argument, reviewed 2026-11-28]; brute-force check for n = 3..7
(`python -I search/min-modulus/groups.py lift`) [numerical, exact]
(This is the equality case reported in L3, which is not re-checked here.)

*Consequence (barrier).* Suppose a lower-bound argument uses only that the target group is a
finite abelian group carrying a valid n-family. Then it cannot give more than 2^{n−1}. This
covers every "distinct elements" argument of the following type: choose F ⊆ L whose pairwise
differences all lie in D; then the values Σ c_i g_i, c ∈ F, are pairwise distinct, so |G| ≥ |F|.
By A1 such an F always has |F| ≤ 2^{n−1}. The anchor argument of L3 is this with
F = {Σ_{i∈S}(e_j − e_i) : S ⊆ [n]∖{j}}, so it is already optimal within the method.
[own argument, reviewed 2026-11-28]
So any bound N ≥ c·2^{n−1} with c > 1 must use a property of ℤ_N that fails for (ℤ/2)^{n−1}, for
example |G[2]| ≤ 2 (G[2] = {x : 2x = 0}).

**A2 (lifting lemma).** Let h_0 = 0, h_1, …, h_{n−2} be a valid (n−1)-family in G. Then
(0, h_0), …, (0, h_{n−2}), (1, 0) is a valid n-family in ℤ/2 × G.
*Proof.* Let c ∈ L with min c ≥ −1 (all n coordinates); by −D = D this suffices. Write c_i for
the old indices and c_* for the new element, so c_* + Σ c_i = 0 and
Σ c_i (0, h_i) + c_*(1, 0) = 0. The first coordinate gives c_* even and ≥ −1, so c_* ∈ {0, 2, 4, …}.
Put c'_0 = c_0 + c_* and c'_i = c_i for i ≥ 1. Then c' ≥ −1, Σ c' = 0 and
Σ c'_i h_i = Σ c_i h_i + c_* h_0 = 0. By validity c' = 0. So c_i = 0 for i ≥ 1 and c_0 = −c_*.
Since c_0 ≥ −1 and c_* ≥ 0 is even, c_* = 0. ∎ The n elements are distinct because the h_i are.
[own argument, reviewed 2026-11-28]; checked by brute force in the cases below [numerical, exact]

*Corollary A2′ (no analogue of Conjecture 1's order bound for ℤ/2 × ℤ_M when n is not a power of 2).* Let n ≥ 3, m′ := ⌊log₂(n−1)⌋ and
M := 2^{n−1} − 2^{m′}. By [Fon26] Thm A (preprint, with the author's Lean proof, not re-checked
here), {2^k − 1 : 0 ≤ k ≤ n−2} is valid mod M. With A2, ℤ/2 × ℤ_M carries a valid n-family of
order 2^n − 2^{m′+1}. Compare the conjectured cyclic minimum 2^n − 2^{⌊log₂ n⌋}. We have
m′ + 1 ≥ ⌊log₂ n⌋, with equality iff n is a power of 2. So the rank-2 order is strictly smaller
unless n is a power of 2, where the two are equal. Also M is even, since 1 ≤ m′ < n−1, so
ℤ/2 × ℤ_M is not cyclic and has |G[2]| = 4. [own argument, reviewed 2026-11-28], conditional on
[preprint: Fon26, Thm A] for n ≥ 8 (for n = 3..7 the brute force below suffices).
Brute-force check of the construction, enumerating all k with Σ k_i = n
(`python -I search/min-modulus/groups.py lift`, which also checks A1) [numerical, exact]: valid in ℤ2×ℤ2, ℤ2×ℤ6, ℤ2×ℤ12, ℤ2×ℤ28, ℤ2×ℤ60 for n = 3..7
(orders 4, 12, 24, 56, 120 against the conjectured 6, 12, 28, 60, 124).
*Consequence.* A proof of Conjecture 1 cannot rely only on "G has rank ≤ 2" or "|G[2]| ≤ 4". It
must use cyclicity more sharply. This does not rule out a constant-factor bound from such
properties: ℤ/2 × ℤ_M still has order about 2^n.

**A3 (numerics: least group orders).** `search/min-modulus/groups.py` (DFS over families with
g_0 = 0, pruning invalid prefixes; every subfamily of a valid family is valid, since an invalidating
c on a subfamily extends by zeros [own argument, reviewed 2026-11-28 (reviewer-loop, PR #116)]). It runs over every abelian group of
order ≤ 31, given by invariant factors. Reproduce with `python -I search/min-modulus/groups.py 5 31`
(n ≤ 5, orders ≤ 31; rerun 2026-11-28 with the output below). Least orders carrying a valid n-family:
n = 3: 4 (ℤ2²), next 6 (ℤ6); n = 4: 8 (ℤ2³), next 12 (ℤ2×ℤ6 and ℤ12); n = 5: 16 (ℤ2⁴), next 24
(ℤ2²×ℤ6 and ℤ2×ℤ12), and the first cyclic order is 28. So for n = 5 nothing of order 17–23
carries a valid family, while order 24 does, but only for non-cyclic groups.
[numerical, exact exhaustive search; Python, not Lean], reviewed 2026-11-28

**Failed approaches (MM3).**
- *Second anchor, or doubled weights.* Take the anchor family
  U = {u_S = Σ_{i∈S}(e_j − e_i)}. Add W_k = {u_S + (e_j − e_k) : k ∈ S}, which has a −2 at k.
  The pairs in W_k ∪ {u_T : k ∈ T} all differ by elements of D, but that union has only 2^{n−1}
  elements. For k ∈ S and k ∉ T the pair (w_S, u_T), w_S := u_S + e_j − e_k, differs by
  w_S − u_T = (|S| + 1 − |T|)e_j − 1_S + 1_T − e_k, whose k-entry is −2. If |T| ≥ |S| its
  j-entry is ≤ 1 and so max ≤ 1: the difference lies in D and validity excludes the collision.
  Only the pairs with |T| ≤ |S| − 1 escape D; there the j-entry is ≥ 2 and the only entry below
  −1 is the single −2 at k, and validity does not exclude such vectors. Any family whose
  differences stay in D is capped at 2^{n−1} by A1, so these families cannot help.
  [own argument, unreviewed]
- *Two anchors j ≠ k.* A collision x^{(j)}_S = x^{(k)}_T corresponds to
  c = |S|e_j − |T|e_k − 1_S + 1_T. Once |S|, |T| ≥ 2 this has an entry ≥ 2 (at j) and an entry
  ≤ −2 (at k), so it is not in D and validity does not control the overlap.
  [own argument, unreviewed]

**The gap (precise).** Within the distinct-values method (the Consequence of A1), proving
N ≥ c·2^{n−1} with c > 1 needs a family F ⊆ L such that, for every valid family a_0, …, a_{n−1}
in ℤ_N, the values Σ c_i a_i, c ∈ F, take at least c·2^{n−1} distinct values. By A1 some pairwise
differences of F must then lie outside D, so validity alone does not separate those pairs. One
natural route is to control the differences of one extra shape, the one arising in the first
failed approach: d = d′ + e_j − e_k with d′ ∈ D and j ≠ k (equivalently d = d″ − 2e_k with
d″ = d′ + e_j + e_k, d′ ∈ D); Σ d_i = 0, so d is a difference of two elements of L. The pair collides iff
Σ d_i a_i ≡ 0, i.e. Σ d′_i a_i ≡ a_k − a_j (mod N), a translation-invariant relation, and such
collisions must occur for only a few pairs. An input that fails for (ℤ/2)^{n−1} is needed for this, for example one using cyclicity such
as |G[2]| ≤ 2. The natural candidate is that 2x = 0 has at most two solutions in ℤ_N. It plausibly drives the additive
+⌈n/gcd(2, N)⌉ − 1 claimed in L3 (s66lem), whose proof was not read. But
Σ d′_i a_i ≡ a_k − a_j is a different relation, and no mechanism was found that bounds the number
of such collisions by o(2^{n−1}). [own argument, unreviewed] Not attempted: L4's Fourier/MGF method (its paper was
not read); a 2-torsion-sensitive version of Inal's argument.

## Attack on #23 (cyclicity), 2026-11-28

**Outcome: a small additive gain from 2-torsion, no constant factor.** Write G[2] = {x : 2x = 0}.
We prove |G| ≥ 2^{n−1} + n − 1 for odd |G| and |G| ≥ 2^{n−1} + n − 2 when |G[2]| = 2, so a valid
n-set in ℤ_N needs N ≥ 2^{n−1} + n − 1 (N odd) and N ≥ 2^{n−1} + n − 2 (N even) (T2).
[own argument, reviewed 2026-11-28] For odd N
this is the +⌈n/gcd(2, N)⌉ − 1 claimed in L3 (s66lem, proof not read); for even N and n ≥ 4 it is
larger. It is far from Conjecture 1 and from any c·2^{n−1} with c > 1. For odd-order groups a
dyadic version of the distinct-values method reaches the true minimum for n ≤ 4, but in the boxes
searched not for n = 5 (T3). Setting and notation as in Attack on #88 (L, D, valid family in a
finite abelian group G).

**T1 (difference lemma).** Let g_0, …, g_{n−1} be a valid family in G, and (a, b), (c, d) ordered
pairs of indices with a ≠ b, c ≠ d and g_a − g_b = g_c − g_d. Then (a, b) = (c, d), or
(a, b) = (d, c) and 2(g_a − g_b) = 0. Consequently, for each t ∈ G[2] ∖ {0} at most one unordered
pair {a, b} has g_a − g_b = t.
*Proof.* Put v = e_a − e_b − e_c + e_d ∈ L, so Σ v_i g_i = 0. v = 0 only if (a, b) = (c, d). An
entry of v is ≥ 2 only if a = d, and ≤ −2 only if b = c. If both hold, v = 2e_a − 2e_b: the second
alternative. Otherwise min v ≥ −1 or max v ≤ 1, so v ∈ D, against validity. For the consequence,
t = −t lets both pairs be oriented with difference t, and the first part makes them equal as
unordered pairs. ∎ [own argument, reviewed 2026-11-28]
*Count.* Let k := #{2g_i : i ∈ [n]}. The relation 2g_a = 2g_b (g_a − g_b ∈ G[2]) splits [n] into k
classes of sizes s_1, …, s_k ≤ |G[2]|. Each of the Σ C(s_r, 2) pairs inside a class has a nonzero
2-torsion difference, and by T1 these differences are pairwise distinct, so
Σ C(s_r, 2) ≤ |G[2]| − 1. Since C(s, 2) ≥ s − 1, n − k ≤ |G[2]| − 1. Hence
k ≥ max(n − |G[2]| + 1, ⌈n/|G[2]|⌉). [own argument, reviewed 2026-11-28]

**T2 (doubling lemma).** For a valid n-family in a finite abelian group G (n ≥ 2),
|G| ≥ 2^{n−1} + k − 1, with k as in T1. Hence |G| ≥ 2^{n−1} + max(n − |G[2]|, ⌈n/|G[2]|⌉ − 1); in
particular |G| ≥ 2^{n−1} + n − 1 if |G| is odd and |G| ≥ 2^{n−1} + n − 2 if |G[2]| = 2. For
G = ℤ_N (|G[2]| = gcd(2, N)): N ≥ 2^{n−1} + n − 1 for N odd and N ≥ 2^{n−1} + n − 2 for N even.
*Proof.* Fix an anchor j. X := {x_S := Σ_{i∈S}(g_j − g_i) : S ⊆ [n] ∖ {j}} has 2^{n−1} elements
(the anchor argument of L3: x_S − x_T has vector (|S| − |T|)e_j − 1_S + 1_T, which is in D for
S ≠ T). Let Y := {y_i := 2(g_j − g_i) : i ≠ j}. The vector of y_i − x_S is
c = (2 − |S|)e_j − 2e_i + 1_S. If i ∈ S, then c = (2 − |S|)e_j − e_i + 1_{S∖{i}} with |S| ≥ 1: all
entries are ≤ 1 and c_i = −1, so c ∈ D. If i ∉ S and S ≠ ∅: all entries are ≤ 1 and c_i = −2, so
c ∈ D. So y_i = x_S forces S = ∅, that is y_i = 0. Thus Y ∖ {0} is disjoint from X. Also
Y ∪ {0} = 2g_j − {2g_i : i ∈ [n]} has k elements, so |X ∪ Y| = 2^{n−1} + k − 1. The Count of T1
finishes the proof. ∎ [own argument, reviewed 2026-11-28]
*Consistency.* (ℤ/2)^{n−1} (|G[2]| = 2^{n−1}) gives +0, as A1 requires. ℤ/2 × ℤ_M (|G[2]| = 4)
gives +max(n − 4, ⌈n/4⌉ − 1), consistent with A2′.
*Checks.* `python -I search/min-modulus/torsion.py lemma` takes every valid family with g_0 = 0 in
ℤ6, ℤ7, ℤ8, ℤ9, ℤ10, ℤ2², ℤ2×ℤ6, ℤ3² (n = 3); ℤ12 to ℤ16 (ℤ13 carries none), ℤ2³, ℤ2×ℤ6, ℤ3×ℤ9, ℤ5² (n = 4); ℤ28 to
ℤ32 (ℤ29 carries none), ℤ2⁴, ℤ2×ℤ12, ℤ2²×ℤ6, ℤ2×ℤ14 (n = 5), and every anchor j. It asserts |X| = 2^{n−1},
X ∩ Y ⊆ {0}, |X ∪ Y| = 2^{n−1} + k − 1 and k·|G[2]| ≥ n. All pass. In the cyclic groups the least
|X ∪ Y| over families and anchors equals the T2 bound (10 in ℤ12, ℤ14, ℤ16; 11 in ℤ15; 19 in ℤ28,
ℤ30, ℤ32; 20 in ℤ31), so T2 is the most the set X ∪ Y gives there. [numerical, exact; Python, not Lean]
*Comparison.* T2 is below the truth for 3 ≤ n ≤ 8 (equal at n = 2). L4 claims (not re-checked)
N ≥ 2^{n−1} + t_n, t_n = 2^{n−1}/(72(n−1)√((n−1) ln n)). T2 is strictly larger for 4 ≤ n ≤ 17
(t_17 ≈ 8.5 < 15), equal for even N at n = 3 and n = 18 (⌈t_18⌉ = 16), larger for odd N there,
and smaller from n = 19 on (t_19 ≈ 27.8 > 18). Since n ≤ 8 is settled numerically (N4; [Fon26] §7
for n ≤ 7), T2 adds information beyond L4 for 9 ≤ n ≤ 17, and n = 18 for odd N, and beyond the s66lem claim only for even N, and only O(n). [own argument, unreviewed]

**T3 (odd-order groups: dyadic distinct values; a lead).** If |G| is odd, doubling is injective on
G, so Σ c_i g_i ≠ 0 for every c ∈ 2^a D (a ≥ 0) and every valid family. Hence any F ⊆ L with
F − F ⊆ {0} ∪ ⋃_{a≥0} 2^a D gives |G| ≥ |F| for every odd-order G carrying a valid n-family.
[own argument, unreviewed] Exhaustive max-clique search for such F containing 0, coordinates
|c_i| ≤ B and scales 2^a ∈ S (`python -I search/min-modulus/torsion.py clique n B S`, which prints F):
n = 3: 7 (B = 4, S = {1, 2, 4}; B = 6, S = {1, 2, 4, 8}); n = 4: 15 (B = 3, S = {1, 2, 4};
B = 4, S = {1, 2, 4, 8}), but 14 with S = {1, 2} (B = 3 and B = 4); n = 5: 24 (B = 3, S = {1, 2} and {1, 2, 4}),
25 (B = 4, S = {1, 2, 4, 8}). [numerical, exact within each box] For n = 3, 4 the printed F
therefore show |G| ≥ 7 and |G| ≥ 15 for odd |G| (the true odd minima, T4). For n = 5 the boxes
searched give only 25 < 31. A guess that works for n = 2, 4, the subset family
c_A = (n·1_A − |A|·1)/2^{min(ν₂(n), ν₂(|A|))}, A ⊆ [n] (2^n − 1 distinct vectors), fails for
n = 3, 5, 6, 8 (6, 380, 1650 and 13888 pairs with difference outside every 2^a D;
`python -I search/min-modulus/torsion.py pow2`). [numerical, exact]

**T4 (numerics: groups with |G[2]| ≤ 2).** `python -I search/min-modulus/torsion.py orders` runs
the search of A3 over the abelian groups with |G[2]| ≤ 2 of order n, n + 1, … (odd groups up to the
first odd hit, even groups up to the first cyclic hit). n = 3: least order 6 (ℤ6), least odd 7
(ℤ7); n = 4: 12 (ℤ12), odd 15 (ℤ15); n = 5: 28 (ℤ28), odd 31 (ℤ31). So for n ≤ 5 no group with
|G[2]| ≤ 2, cyclic or not, has a valid n-family of order below the conjectured cyclic minimum, and
the least odd order is 2^n − 1. [numerical, exact; Python, not Lean]
This suggests: *for n ≥ 2, an odd-order abelian group with a valid n-family has |G| ≥ 2^n − 1*
(ℤ3 for n = 2). [conjecture; numerical evidence n ≤ 5 here, extended to n ≤ 7 and cyclic n = 8 in U3] It would imply Conjecture 1 for odd N,
since 2^n − 1 > 2^n − 2^⌊log₂ n⌋.

**Failed approaches (#23, cyclicity).**
- *Higher multiples of anchor differences.* 3(g_j − g_i) = x_{{k}} has vector 2e_j − 3e_i + e_k
  (i, k ≠ j distinct), which is neither in D nor 2^a times a D-vector, so neither validity nor
  the 2-torsion count excludes it. [own argument, unreviewed]
- *Doubling the anchor set (odd G).* 2x_S = x_T has vector (2|S| − |T|)e_j − 2·1_{S∖T} − 1_{S∩T}
  + 1_{T∖S}. It is in D when S ⊆ T and T ≠ ∅, or 2|S| ≤ |T| + 1, not when S ⊄ T and 2|S| ≥ |T| + 2, so this
  argument does not bound X ∩ 2X. [own argument, unreviewed]
- *The dyadic step for even N.* With |G[2]| = 2, 2Σ d_i g_i = 0 allows Σ d_i g_i = N/2, so 2D is
  not collision-free and T3 does not transfer. T1 is the only 2-torsion input found here that does.
  [own argument, unreviewed]

**The gap (refined).** (i) Odd |G|: find F_n ⊆ L with F_n − F_n ⊆ {0} ∪ ⋃_{a≥0} 2^a D and
|F_n| ≥ c·2^{n−1} for a fixed c > 1 and all n. That gives |G| ≥ c·2^{n−1} for odd |G|, in particular
N ≥ c·2^{n−1} for odd N. Data: max |F| ≥ 7, 15, 25 for n = 3, 4, 5 (bounded boxes, T3); no
recursive construction n → n + 1 was found, and the subset family c_A works only for n = 2, 4.
Whether this safe set can reach 2^n − 1 = 31 at n = 5 needs a larger box. The method cannot exceed
the least odd order with a valid n-family (31 for n = 5, T4). (ii) Even N: a replacement for (i) is
needed. T1 gives only O(n); a constant factor needs control of the collisions Σ d_i g_i = N/2,
d ∈ D, which validity does not forbid. [own argument, unreviewed] Not attempted: L4's Fourier
method; Inal's paper (not accessed).

## Attack on #129 (refined gap), 2026-11-29

**Outcome: the additive term of T2 doubles; no constant factor.** For n ≥ 4 and any finite abelian
G carrying a valid n-family, |G| ≥ 2^{n−1} + 2(k − 1) (R1), so N ≥ 2^{n−1} + 2n − 2 for N odd and
N ≥ 2^{n−1} + 2n − 4 for N even. For n = 4 this gives Conjecture 1 by hand (already known: [Fon26]
§7, L4). [own argument, unreviewed] It is still O(n). Numerics locate the obstruction: a dyadic
safe family that contains a whole anchor set cannot grow past 2^{n−1} + 2(n − 1), numerically for n = 4, 5, 6 within the boxes searched (R2). The largest
dyadic safe family for n = 5 stays at 25 < 31 in every box tried (R3). Notation as in Attack on #23
(L, D, X, x_S, y_i, k; anchor j). S := ⋃_{a≥0} 2^a D, and val(c) := Σ c_i g_i.

**R0 (two remarks on S).** (a) A nonzero c ∈ L lies in S iff c/2^ν ∈ D, where 2^ν is the largest
power of 2 dividing every entry. *Proof.* If c = 2^a d with d ∈ D and a < ν, then d has even entries.
An even vector with min ≥ −1 has min ≥ 0, so sum 0 forces d = 0; the case max ≤ 1 is the same. ∎
(b) If F ⊆ L has F − F ⊆ S ∪ {0}, then two points of F in one class of L/2L are v + 2u, v + 2u′
with u − u′ ∈ S ∪ {0} (by (a)), and two points in different classes differ by a vector in D. Also
two points of F never lie in one class of L/3L: 3w = 2^a d forces d ∈ 3L ∩ D = ∅. So
|F| ≤ 3^{n−1}. [own argument, reviewed 2026-11-29 (single /review reviewer)] These are the tools for reading the searches R2, R3.

**R1 (reflected doubling).** Let n ≥ 4, g_0, …, g_{n−1} a valid family in a finite abelian group G,
j an anchor, x_all := x_{[n]∖{j}} = (n − 1)e_j − Σ_{i≠j} e_i, y_i = 2e_j − 2e_i as in T2, and
z_i := x_all − y_i = (n − 3)e_j + e_i − Σ_{l∉{j,i}} e_l (i ≠ j). Then
|val(X) ∪ val(Y) ∪ val(Z)| = 2^{n−1} + 2(k − 1), with k = #{2g_i}. Hence
|G| ≥ 2^{n−1} + 2·max(n − |G[2]|, ⌈n/|G[2]|⌉ − 1).
*Proof.* (1) Reflection. For S ⊆ [n] ∖ {j} with complement S^c in [n] ∖ {j}, x_all − x_S = x_{S^c}
(check coordinates: j gives (n − 1) − |S| = |S^c|, and i ≠ j gives −1 + [i ∈ S] = −[i ∈ S^c]).
So z_i − x_S = x_{S^c} − y_i = −(y_i − x_{S^c}). T2's proof shows y_i − x_T ∈ D for every T ≠ ∅.
Since −D = D, z_i − x_S ∈ D for S ≠ [n] ∖ {j}. So val(z_i) ∈ val(X) only if val(z_i) = val(x_all),
that is val(y_i) = 0. (2) Cross terms. For i, l ≠ j, z_l − y_i = (n − 5)e_j + e_i + e_l − Σ_{m∉{j,i,l}} e_m
if i ≠ l, and (n − 5)e_j + 3e_i − Σ_{m∉{j,i}} e_m if i = l. Every entry is ≥ −1 because n ≥ 4, and the
e_i entry is positive, so z_l − y_i ∈ D, and val(Y) ∩ val(Z) = ∅. (3) Count. As in T2,
Y′ := val(Y) ∖ {0} has k − 1 elements and misses val(X). val(Z) = val(x_all) − val(Y), so
val(Z) ∖ {val(x_all)} = val(x_all) − Y′ has k − 1 elements; it misses val(X) by (1) and Y′ by (2).
With |val(X)| = 2^{n−1} (L3's anchor argument) the union has 2^{n−1} + 2(k − 1) elements. The bound
on k is the Count of T1. ∎ [own argument, reviewed 2026-11-29 (single /review reviewer)]
*Edge cases.* n = 3: for i ≠ l, z_l − y_i = (−2, 1, 1) is in D, but for i = l it is −2e_j + 3e_i − e_m, which is not in D, so (2) fails. The
bound is not claimed for n = 3, and T2 is the bound there. n = 4: the −1 sum in (2) is over one index
(i ≠ l) or two (i = l), and the j-entry is −1, so (2) holds. (ℤ/2)^{n−1} (k = 1) gives +0, as A1
requires. ℤ/2 × ℤ_M (|G[2]| = 4) gives +2·max(n − 4, ⌈n/4⌉ − 1), below A2′'s orders. Both are
consistent.
*Corollaries.* For G = ℤ_N and n ≥ 4: N ≥ 2^{n−1} + 2n − 2 if N is odd (k = n), and
N ≥ 2^{n−1} + 2n − 4 if N is even (k ≥ n − 1). For n = 4 that is N ≥ 14 (odd) and N ≥ 12 (even), so no
valid 4-set exists mod N < 12. This is Conjecture 1 for n = 4, from T1, T2 and R1 (with L3's anchor count).
[own argument, reviewed 2026-11-29 (single /review reviewer)] The new term 2n − 4 is larger than L4's claimed t_n (not re-checked) for
4 ≤ n ≤ 19 (t_19 ≈ 27.8 < 34) and smaller from n = 20 on (t_20 ≈ 50.8 > 36); since n ≤ 8 is settled numerically (N4), R1 adds information beyond L4 for 9 ≤ n ≤ 19. [own argument, reviewed 2026-11-29 (single /review reviewer)]
For odd |G|, X ∪ Y ∪ Z is itself a T3 family: Y − Y and Z − Z lie in 2D, X − Y lies in D ∪ 2D by
T2, X − Z by (1), and Y − Z by (2) (n ≥ 4). [own argument, reviewed 2026-11-29 (single /review reviewer)]
*Check.* `python -I search/min-modulus/dyadic.py reflect` takes every valid family with g_0 = 0 in
ℤ12 to ℤ16, ℤ2³, ℤ2×ℤ6, ℤ3×ℤ9, ℤ5² (n = 4) and ℤ28 to ℤ32, ℤ2⁴, ℤ2×ℤ12, ℤ2²×ℤ6, ℤ2×ℤ14 (n = 5),
and every anchor. It asserts that z_l − y_i ∈ D and that |val(X ∪ Y ∪ Z)| = 2^{n−1} + 2(k − 1)
exactly. All pass. The least values of |val(X ∪ Y ∪ Z)| are, for n = 4: 12 for ℤ12, ℤ14 and ℤ16, 14 for ℤ15, 8 for ℤ2³,
10 for ℤ2×ℤ6, and 14 for ℤ3×ℤ9 and ℤ5²; for n = 5: 22 for ℤ28, ℤ30 and ℤ32, and 24 for ℤ31.
[numerical, exact; Python, not Lean]

**R2 (the anchor set is rigid; numerics).** `python -I search/min-modulus/dyadic.py extend n B`
lists every c ∈ L ∖ X with |c_i| ≤ B and c − x ∈ S for all x ∈ X, then finds the largest clique
among them. For n = 4, 5 (B = 4) and n = 6 (B = 3), the candidates are exactly the 2(n − 1) points
Y ∪ Z, so the largest T3 family containing a whole anchor set is X ∪ Y ∪ Z, of size
2^{n−1} + 2(n − 1) (14, 24, 42). For n = 3 there are 6 candidates and the best total is 7.
[numerical, exact within each box] So a dyadic family of size c·2^{n−1}, c > 1, must leave out part
of every anchor set (in these boxes).

**R3 (the n = 5 clique number; numerics).** `python -I search/min-modulus/torsion.py clique 5 B
1,2,4,8,16` gives max |F| = 25 for B = 5, 6 and 8, as for B = 4 (T3). The family printed for B = 5
has 24 even points and one odd point. By R0 (b), the halves u of the even points v = 2u form a T3
family, of size 24. [numerical, exact within each box] So in no box tried does the dyadic safe set reach
2^n − 1 = 31 at n = 5. The search for n = 6, B = 3 did not finish in 10 minutes.

**Failed approaches (#129).**
- *Extending a whole anchor set.* It stops at X ∪ Y ∪ Z (R2, numerical).
- *Products.* For F_1 ⊆ L_{n_1}, F_2 ⊆ L_{n_2} on disjoint coordinates, a difference (2^a d_1, 2^b d_2)
  is in S only if a = b, and then only if d_1 and d_2 satisfy the same one of "min ≥ −1" and "max ≤ 1".
  Neither holds in general. [own argument, unreviewed]
- *Recursion n → n + 1 by an anchor step,* F ∪ (F + e_j − e_n) with F ⊆ L_n × {0}. A difference
  2^a d + e_j − e_n with a ≥ 1 is odd. It lies in D only if 2^a d ≥ 0 off j, which fails for
  general d. [own argument, unreviewed]
- *Sign-split star sets.* In the coordinates t ↦ (Σt)e_j − t, the set {0,1}^{n−1} ∪ {0,−1}^{n−1} has
  2^n − 1 points, but (1, 1) − (−1, 0) = (2, 1) is not in S (n = 3). [own argument, unreviewed]
  Families with t ∈ {−1, 0, 1}^{n−1} lie in the box |c_i| ≤ n − 1, so for n = 5 they are covered by R3.

**The gap (after #129).** (i) Odd |G|. A dyadic family F_n with |F_n| ≥ c·2^{n−1}, c > 1, is still
missing. By R2 (numerically, n = 4, 5, 6 within the boxes searched) it cannot contain a whole anchor set. By R3 the clique method seems to stop at 25 for
n = 5, below the least odd order 31. If so, then even with c > 1 it cannot prove the odd-order
conjecture of T4. Closing that conjecture needs an input that F − F ⊆ S ∪ {0} does not see. One
example is the minimum index of an odd-index sublattice K ⊆ L with K ∩ D = ∅, which equals the least
odd order with a valid n-family. (ii) Even N. R1 is the substitute found here, and it gives
+2n − 4. A constant factor still needs control of the collisions Σ d_i g_i = N/2, d ∈ D.
[own argument, unreviewed]

## Attack on #171 (gap after R1), 2026-11-29

**Outcome: a new input that breaks the dyadic-clique cap for n = 5, 6, and the odd-order
conjecture checked further; no general c·2^{n−1} bound.** The new input is the lattice structure of
the kernel K: collisions between values form cosets of K, and K is closed under subtraction. A
Cauchy–Schwarz count over the cosets (U1) then gives, for odd |G|, |G| ≥ 28 at n = 5 (clique method:
25, R3) and |G| ≥ 54 at n = 6 (R1: 42). Its even variant gives 23 (n = 5) and 44 (n = 6) for
|G[2]| ≤ 2, against R1's 22 and 40 (U2). All of this is for small n only. The odd-order conjecture
of T4 now holds for every odd-order group for n ≤ 7, and for cyclic groups for n = 8 (U3). Notation
as in Attack on #129 (L, D, S, val; φ: L → G, c ↦ Σ c_i g_i; K := ker φ).

**U1 (collision bound).** Let g be a valid n-family in a finite abelian group G, let f ≥ 0 be finitely
supported on L, and put R_f(w) := Σ_c f(c) f(c + w). Then
|G| ≥ (Σ f)² / (R_f(0) + M), where M is the largest value of Σ_{w∈W∖{0}} R_f(w) over finite W ⊆ L
with 0 ∈ W = −W and every difference of two distinct elements of W outside the set E. Here E := S
if |G| is odd. If |G[2]| ≤ 2, E := D, and in addition two elements w = 2d, w′ = 2d′ of W with
d, d′ ∈ D and d ≠ ±d′ must have d − d′ ∉ D and d + d′ ∉ D.
*Proof.* Put F_x := Σ_{c∈x} f(c) for a coset x of K. At most |L/K| = |φ(L)| ≤ |G| of them are
nonzero, so by Cauchy–Schwarz (Σ f)² = (Σ_x F_x)² ≤ |G| Σ_x F_x². And
Σ_x F_x² = Σ_{c − c′ ∈ K} f(c) f(c′) = Σ_{w∈K} R_f(w). Take W := {0} ∪ (K ∩ supp R_f). It is finite
and symmetric, and differences of distinct elements are in K ∖ {0}. Then Σ_{w∈K} R_f(w) ≤ R_f(0) + M
once W meets the constraints. Odd |G|: for d ∈ D and a ≥ 0, φ(2^a d) = 2^a φ(d) ≠ 0, since
φ(d) ≠ 0 (validity) and doubling is injective on G. So K ∩ S = ∅. |G[2]| ≤ 2: K ∩ D = ∅ by
validity. If 2d, 2d′ ∈ K with d, d′ ∈ D, then φ(d), φ(d′) are nonzero elements of G[2], so both equal
the unique t ≠ 0 there. Hence φ(d − d′) = 0 and φ(d + d′) = 2t = 0. So d ∓ d′ ∈ K ∖ {0} (for d ≠ ±d′)
lies outside D. ∎ [own argument, reviewed 2026-11-30]; the coset bound and the constraints on K are
[Lean: `MinModulusU1.collision_bound`, `kernel_disjoint_S`, `kernel_disjoint_D`, `kernel_two_torsion`],
the choice of W and the bound by M are on paper
The maximum M exists: the constraints pass to subsets and the weight of W depends only on
W ∩ supp R_f, so one may take W ⊆ {0} ∪ supp R_f, a finite set (supp R_f ⊆ supp f − supp f).
For odd |G| and f = 1_F with F − F ⊆ S ∪ {0} (a T3 family), supp R_f ⊆ S ∪ {0}, so every admissible
W has weight 0, M = 0, and the bound is |F|²/|F| = |F|. So U1 contains the clique method of T3/R3. The constraints on W are pairwise only, so the maximisation over W is a
max-weight clique problem.

**U2 (numerics).** f(c) = λ^{#{i : c_i ≠ 0}} on T_n := L ∩ {−1, 0, 1}^n (19, 51, 141 points for
n = 4, 5, 6), with integer weights (λ = p/q, f = p^{nz} q^{n−nz}). M is computed by OR-Tools CP-SAT,
and the bound reported uses CP-SAT's proven upper bound on M. For n = 5, networkx's exact
max_weight_clique gives the same optimum. [numerical; solver optimum for n = 5 (both cases) and
n = 6 (|G[2]| ≤ 2); for n = 6 odd only CP-SAT's proven upper bound at a 400 s limit, not an optimum;
CP-SAT and networkx output, not an independently checked certificate; script not committed]

| n | case | λ | M | bound | so | R1 | least order (T4, U3, N4) |
|---|---|---|---|---|---|---|---|
| 5 | odd | 3/4 | optimal | 27.80 | \|G\| ≥ 28 | 24 | 31 |
| 6 | odd | 3/4 | upper bound (400 s, not optimal) | 53.28 | \|G\| ≥ 54 | 42 | 63 |
| 5 | \|G[2]\| ≤ 2 | 7/10 | optimal | 22.29 | \|G\| ≥ 23 | 22 | 28 |
| 6 | \|G[2]\| ≤ 2 | 7/10 | optimal | 43.94 | \|G\| ≥ 44 | 40 | ≤ 60 (cyclic: 60, N4; non-cyclic orders 50, 54 not searched) |

The best W found for n = 6 (odd) would give 58.26 if it were optimal. For n = 4 the box T_4 gives only
12.36 < 15 (T3's clique gives 15). The λ were not tuned beyond a small sweep (n = 5: λ ∈ [0.5, 1.5]).
Check: for the valid family {0, 1, 3, 7, 15} in ℤ31, Σ_{w∈K} R_f(w) is below R_f(0) + M for
λ = 0.8, 1, 1.2, 1.5. [numerical, exact; script not committed]
As multiples of 2^{n−1}, the odd bounds are 1.74 (n = 5) and ≥ 1.66 (n = 6), and the even bounds
1.39 and 1.37. These are the first c > 1 multiples obtained here, but only for n = 5, 6, where the
exact minima are known anyway (T4, U3, N4), except n = 6 with |G[2]| ≤ 2, where the non-cyclic
groups ℤ5×ℤ10, ℤ3×ℤ18, ℤ3²×ℤ6 (orders 50, 54) were not searched. They are evidence about the method, not new facts about
those n.

**U3 (odd-order conjecture, numerics).** The conjecture is: odd |G| with a valid n-family has
|G| ≥ 2^n − 1. For n = 6, 7, orders below 2^{n−1} + 2(n − 1) are excluded by R1 [Lean: `r1_card`]
with k = n, which holds for odd |G| since doubling is injective (T1's Count with |G[2]| = 1;
[own argument, reviewed 2026-11-28], not in Lean for general G). n = 2 is trivial (|G| ≥ 3) and
n = 3, 4, 5 are T4.
- Cyclic: `search/min-modulus/search.rs` (`search n Nlo Nhi`), run for n = 6 (N = 32..64), n = 7
  (64..128) and n = 8 (128..256). There is no valid set mod any odd N < 2^n − 1, and a valid set
  exists mod 2^n − 1 = 63, 127, 255 ({2^k − 1} for 63 and 127). (For n = 8, N4 already covered
  N ≤ 247. The new part is N = 249, 251, 253.) The output of these runs is not committed
  (`n8_results.txt` holds only the earlier N4 runs), and the valid set found mod 255 is not recorded.
- Non-cyclic: a separate DFS over ℤ_{m_1} × … (the DP of N4 run on group tables, g_0 = 0, no
  further symmetry reduction; script not committed). It found no valid family in ℤ3×ℤ15 and ℤ7² (n = 6),
  or in ℤ3×ℤ27, ℤ9², ℤ3²×ℤ9, ℤ3⁴, ℤ3×ℤ33, ℤ3×ℤ39, ℤ11², ℤ5×ℤ25, ℤ5³ (n = 7). These are
  all the non-cyclic abelian groups of odd order in [43, 61] and [77, 125] (enumeration rechecked at
  review). It also found none in ℤ5×ℤ15 (order 75, already excluded by R1). Validation: it reproduces T4 (no valid
  5-family in ℤ29, ℤ3×ℤ9, ℤ5², ℤ3³; valid in ℤ31; no 4-family in ℤ3²) and agrees with search.rs on ℤ59,
  ℤ61, ℤ63, ℤ125, ℤ127.

So **the odd-order conjecture holds for n ≤ 7 (all odd-order abelian groups: n = 3..5 by T4,
n = 6, 7 here) and for cyclic groups at n = 8.** [numerical, exact exhaustive search; cyclic:
`search.rs` (Rust), run output not committed; non-cyclic: uncommitted DFS script; not Lean] Non-cyclic odd orders for n = 8
(143 ≤ |G| ≤ 253) were not searched.

**Failed approaches (#171).**
- *Chromatic number without the lattice.* val colours the S-difference graph Γ_F on any F ⊆ L
  properly (odd |G|), so |G| ≥ χ(Γ_F) ≥ |F|/α(Γ_F). On T_5, χ = 23 (SAT, pysat) and ω = 21, both
  below U1's 28 on the same set. On L ∩ {−2..2}^4, χ = 15 (SAT solver output, no independent
  certificate; script not committed). Proper colourings ignore the fact that
  colour classes are cosets of one lattice, and U1 shows that this structure is worth more.
  [own argument, unreviewed]; [numerical, exact]
- *Volume (Blichfeldt).* The lattice points of H ∩ (−2, 2)^n are {−1, 0, 1}-vectors, all in D ∪ {0}.
  So the translates of C = H ∩ (−1, 1)^n by K are disjoint, which gives [L : K] ≥ vol(C)/√n
  = 2^{n−1}σ_n/√n. Here σ_n → √(6/π) is the central-section volume of the unit cube, so this is
  below 2^{n−1}. The box cannot be enlarged to (−3, 3)^n, since (2, −2, 1, −1) ∉ S.
  [own argument, unreviewed]
- *Even N via {1, 2}-dyadic families.* If F − F ⊆ {0} ∪ D ∪ 2D and |G[2]| = 2, then val(c) = val(c′)
  forces c − c′ = 2d with φ(d) = t. Three points in one fibre would give a difference 2(d′ − d) with
  d′ − d ∈ D ∩ K, which is impossible. So fibres have size ≤ 2 and |val(F)| ≥ |F| − ν (ν the size of a
  matching of colliding pairs). This is at most |F|, and |F| ≤ 24 < 28 for n = 5 in the boxes of T3
  (scales {1, 2}), so it cannot reach the even minimum. [own argument, unreviewed]; [numerical, exact
  within each box]

**The gap (after #171).** (i) Odd |G|. A c·2^{n−1} bound (c > 1) for all n would follow from U1 with
f = λ^{nz} on T_n (or another explicit f) and an *analytic* upper bound
M ≤ (Σ f)²/(c·2^{n−1}) − R_f(0) on the max-weight W. Data: c ≈ 1.74 (n = 5), ≥ 1.66 (n = 6). Here
(Σ f)²/R_f(0) grows like ((1 + 2λ)²/(1 + 2λ²))^n, at most 3^n. So everything rests on how much
collision mass a symmetric S-difference-free set W of vectors with entries in [−2, 2] can carry. No
such bound was found. U1 can never exceed the least odd index of a sublattice K ⊆ L with K ∩ S = ∅,
which is the least odd order (U3: 2^n − 1 for n ≤ 7). (ii) |G[2]| ≤ 2 (even N). The same with U1's
even constraints. Data 1.39, 1.37 (n = 5, 6). The 2-torsion constraint used is only pairwise on
W ∩ 2D. Stronger necessary conditions (on W ∩ 4D, via G[4]) were not tried. [own argument, unreviewed]

## Review

- **2026-11-27.** Two independent reviewers (mathematics; claims and citations).
  - M1/C1 (L3, "2^{n−1} = c^n with c = 2" false): fixed; now "2^{n−1} ≥ (√2)^n for n ≥ 2, so if
    Inal's bound holds (not re-checked here), the §8 remark is out of date".
  - M2 (L3's equality case already excludes N = 128): fixed; Attack ideas and LEDGER MM2 now give
    129 ≤ N ≤ 247 from L3 alone, attributed to the claimed, not re-checked results.
  - C2 (Verdict overclaims): fixed; "open for every n ≥ 8" → "no resolution … found in the works
    searched"; lower bound marked claimed, not re-checked; "three independent AI-assisted groups"
    → "several groups have posted related work (L3–L5)".
  - C3 (LEDGER "still open for n ≥ 8"): fixed; now "not found resolved for n ≥ 8 in the works
    searched (notes, Search scope)".
  - C4 (L4 row label invalid): fixed; now [preprint: Sun16z/min-modulus-gap README, Zenodo
    10.5281/zenodo.24586140], not re-checked.
  - C5 (missing ledger rows): fixed; rows added for the openness verdict, translation/unit-scaling
    invariance (now [own argument, reviewed 2026-11-27], checked by the mathematics reviewer),
    Lemma 1, the L2 match check (still unreviewed) and N3.
  - C6 (LEDGER MM2 conditional range): fixed; MM2 states that N < 129 rests on Inal's/L3's claimed
    bound, not re-checked, and that the unconditional target is 8 ≤ N < 248.
  - C7 (PROBLEMS P3 "is known"): fixed; now "is claimed (Inal, OSF preprint, not accessed; reported
    with Lean proofs by third parties, not re-checked)".
  - C8 (PROBLEMS P3 scout lines): fixed; Conjecture 1 quoted as in notes L1, §7 → §8, openness
    evidence marked superseded 2026-11-27, "N < 252" → "N < 248 (corrected 2026-11-27; the scout
    wrote 252)".
- **2026-11-27, reviewer-loop on PR #89** (sha a057762).
  - R1 (Statement note on #87 out of date): fixed; now says #87 was retargeted to N < 248.
  - R2 (#87's body gave 128 ≤ N ≤ 247): fixed; #87's body now gives the conditional range
    129 ≤ N ≤ 247 (resting on Inal's claimed bound, not re-checked) and the unconditional range
    8 ≤ N ≤ 247, matching LEDGER MM2.
- **2026-11-27, /review of N4** (one fresh read-only reviewer, budget-limited; saw only the
  definition, N4, `search/min-modulus/` and LEDGER MM2). No blocking findings. Minor points:
  - M1 (a missing N line would pass silently): rebutted for this run; `n8_results.txt` has a line
    for every N in 8..248, and only N = 248 has valid sets.
  - M2 (`VERIFY=1` covered N ≤ 200 only, so bits 192–255 of the quick filter were cross-checked
    only through the main run): acknowledged; N4 already states the range. Open, optional: rerun
    `VERIFY=1` on N = 201..247.
  - M3 (plain mode covers N = 8..180 and 247 only): already stated in N4; no change.
  - M4 (N4 says the N = 248 example was checked by brute force, but the results file does not
    record it): acknowledged; that check was run in the session and is not logged in the file.
  - The author checked the symmetry step separately (d ≡ u·gcd(d, N) for a unit u; a positive
    a_1 with gcd(a_1, N) ≥ g has a_1 ≥ g). Its label stays "own argument" until the PR review.
- **2026-11-28, reviewer-loop on PR #100** (sha c3d4069).
  - F1 (search code under `tools/`): fixed; `search.rs`, `README.md` and `n8_results.txt` moved to
    `search/min-modulus/`, paths updated in N4, the Review and Log entries and LEDGER.
  - F2 (no-filter cross-check range said 199..215, file starts at 198): fixed in N4 (iii) and the
    `n8_results.txt` section header.
  - F3 (open items in the PR body had no issues): the optional `VERIFY=1` rerun is not tracked;
    the reviewer ran `VERIFY=1` on N = 230..247 (no failure, identical node counts), so N ≤ 200
    and 230..247 have a `VERIFY` pass, 198..215 also have the no-filter build, and only
    N = 216..229 have neither cross-check. A Lean or
    `decide` certificate for n = 8 is not tracked either (judged too expensive).
  - F4 (a panicking task aborts the run without a SUMMARY): fixed; the README states that a run
    without a line for every N and a SUMMARY is invalid.
  - The reviewer checked the symmetry step independently and found it sound; its label is now
    `[own argument, reviewed 2026-11-28]` in the Claims table and LEDGER MM2.
- **2026-11-28, /review of Attack on #88** (two fresh reviewers: mathematics M, claims C). Each
  finding was checked against the text before fixing; none was rebutted.
  - M1 (blocking; gap's extra shape d′ − 2e_k has Σ d = −2, so it is not a difference in L, and
    the relation Σ d′_i a_i ≡ 2a_k is not translation-invariant): fixed; the shape is now
    d′ + e_j − e_k with d′ ∈ D (equivalently d″ − 2e_k with d″ = d′ + e_j + e_k), which is what failed approach
    1 produces, and the collision relation is Σ d′_i a_i ≡ a_k − a_j.
  - M2 ("it suffices to control …" not argued): fixed; now "One natural route is to control …".
  - M3 (gap assumes the distinct-values method silently, "stay distinct" vs "few collisions"):
    fixed; the gap opens "Within the distinct-values method" and asks for at least c·2^{n−1}
    distinct values.
  - M4 (failed approach 1, difference and D-membership misstated): fixed; the difference is
    (|S|+1−|T|)e_j − 1_S + 1_T − e_k (k ∈ S ∖ T); for |T| ≥ |S| it lies in D (max ≤ 1); only
    |T| ≤ |S| − 1 escapes D, and there the single −2 at k is the only entry below −1.
  - M5 (two anchors, "entries ≤ −2 in both signs"): fixed; now "an entry ≥ 2 (at j) and an entry
    ≤ −2 (at k)" (checked: j-entry |S| + [j ∈ T], k-entry −|T| − [k ∈ S]).
  - M6/C2 ("Conjecture 1 fails for non-cyclic rank-2 groups" overstates): fixed in the Outcome,
    the A2′ heading, the Claims row and LEDGER; now "the order bound of Conjecture 1 has no
    analogue for ℤ/2 × ℤ_M when n is not a power of 2 (equal when it is)", conditional on
    [preprint: Fon26, Thm A] for n ≥ 8, brute force for n = 3..7.
  - M7 (A2 uses c_* ≥ −1 unstated): fixed; the proof starts "Let c ∈ L with min c ≥ −1 (all n
    coordinates); by −D = D this suffices."
  - M8 ("cannot beat 2^{n−1} by a constant factor" weaker than A1): fixed; Outcome now says such
    arguments cannot give any bound above 2^{n−1}.
  - C1 (LEDGER MM3 and failed-approach entry drop the condition): fixed; both now state A2′ is
    conditional on [preprint: Fon26, Thm A], brute force n = 3..7 [numerical, exact].
  - C3 (label "negative result" not allowed): fixed; label [own argument, unreviewed], "negative
    result" moved into the claim text.
  - C4 (A3 reproduction command missing): fixed; `python -I search/min-modulus/groups.py 5 31`
    added (rerun 2026-11-28, output matches A3), and the `lift` command added at A1 (it was
    already at A2′).
  - C5 (subfamily claim unlabelled): fixed; labelled [own argument, unreviewed] with the reason
    (an invalidating c on a subfamily extends by zeros).
  - Both reviewers checked A1, the A1 barrier, A2, A2′ and the A3 numerics and found them correct;
    those labels are now "reviewed 2026-11-28". The restated gap, the failed approaches and the
    subfamily remark stay unreviewed.
  - Reviewer-loop comment on PR #116 (sha 8e40670), findings answered 2026-11-28; none rebutted.
  - P1 (blocking; "equivalently d″ − 2e_k with Σ d″ = 2" is vacuous): fixed; now
    "d″ = d′ + e_j + e_k, d′ ∈ D", here and in the M1 entry above.
  - P2 (blocking; A2′ heading overclaims for n a power of 2): fixed; heading, Claims row A2′ and
    LEDGER MM3 now restrict the "no analogue" clause to n not a power of 2.
  - P3 (blocking; "a cyclic-only input is needed" not implied by A1, A2′): fixed; now "an input
    that fails for (ℤ/2)^{n−1}, for example one using cyclicity such as |G[2]| ≤ 2", in the gap,
    LEDGER MM3 and the LEDGER failed-approaches bullet.
  - P4 (A3 labels inconsistent): fixed; the reviewer checked the subfamily lemma, so it is now
    [own argument, reviewed 2026-11-28 (reviewer-loop, PR #116)].
  - P5 (claim about unread L3): fixed; "the definition as reported for L3".
  - P6 (LEDGER omits "for n ≥ 8"): fixed in LEDGER MM3 and the failed-approaches bullet.
  - Reviewer-loop comment on PR #116 (sha 12b5429), answered 2026-11-28; not rebutted.
  - Q1 (blocking; the PR body's A2′ bullet still says "no analogue" without "for n not a power
    of 2"): fixed in the PR body. The notes and LEDGER already carried the restriction.
- **2026-11-28, /review of Attack on #23** (one fresh reviewer; no mathematical error, 10 wording
  findings; T1 and T2 relabelled reviewed 2026-11-28).
  - R1 (LEDGER MM4 range vs L4): fixed; now above L4's claimed bound for 4 ≤ n ≤ 17 (odd N also n = 3, 18), below from n = 19.
  - R2 (odd-N case coincides with s66lem; Comparison sentence): fixed; added to the T2 row and LEDGER MM4, Comparison reworded.
  - R3 ("below the truth wherever known"): fixed; now "for 3 ≤ n ≤ 8 (equal at n = 2)".
  - R4 (torsion.py lemma mode did not check the stated bound): fixed; asserts worst >= bnd and k >= n − |G[2]| + 1.
  - R5 (Checks group lists): fixed; ℤ13 and ℤ29 carry none.
  - R6 (T3 "14 with S = {1, 2}"): fixed; boxes B = 3 and B = 4 added.
  - R7 ("only 2-torsion input"): fixed; now "found here".
  - R8 (S ⊆ T membership in D): fixed; now S ⊆ T and T ≠ ∅.
  - R9 (label [arithmetic], MM4 cell label): fixed; [own argument, unreviewed]; MM4 cell split into reviewed label and numerical check.
  - R10 (Outcome label placement): fixed; label now right after the Outcome statement.
- **2026-11-29, reviewer-loop on PR #130** (sha b58ea22; no blocking findings; the reviewer
  re-derived T1, the Count and T2 by hand and reran `torsion.py`).
  - F1 (the "reviewed" label rests on one /review reviewer, not two): fixed; recorded here that the
    /review pass above was single-reviewer and that the reviewer-loop on PR #130 independently
    re-derived T1 and T2, and the T2 row now says so.
  - F2 (odd-N case of T2 is also claimed in L3, so a bare `[own argument]` overstates novelty):
    fixed; T2 row now reads "odd-N case also claimed in L3 (s66lem, not re-checked)" next to the
    label, and the PR body headline marks the odd-N bound "(odd N: as claimed in L3)".
  - F3 (Comparison: "9 ≤ n ≤ 18" but at n = 18 T2 only equals L4 for even N): fixed; now
    "9 ≤ n ≤ 17, and n = 18 for odd N".
- **2026-11-29, reviewer-loop on PR #130** (sha 11b6237; 1 blocking finding, on the PR body).
  - F1 (PR body still said "9 ≤ n ≤ 18"): fixed; PR body now reads "9 ≤ n ≤ 17, and n = 18 for odd N".
  - F2 (LEDGER MM4 lacked the F1/F2 qualifiers of the T2 row): fixed; MM4 now carries the same
    label and the "odd-N case also claimed in L3" note.
- **2026-11-29.** /review of Attack on #129 (one fresh reviewer): R0, R1 and the corollaries
  (including n = 4 and the crossover 4 ≤ n ≤ 19) re-derived and found correct; `dyadic.py reflect` rerun,
  all assertions pass. Findings, all fixed: (1) overclaim, R2 restated as general in the Outcome and the
  gap: now "numerically, n = 4, 5, 6 within the boxes searched"; (2) LEDGER "boxes n ≤ 6" → "n = 4, 5, 6";
  (3) n = 3 edge case misstated: (2) fails only for i = l; (4) n = 4 corollary also uses T2 and L3's
  anchor count: attribution fixed; (5) unlabeled "X ∪ Y ∪ Z is a T3 family": labeled, n ≥ 4 noted;
  (6) garbled least-values list: rewritten per group (the four non-cyclic n = 5 minima dropped, not
  re-checked); (7) R3 wording "halves u of the even points"; (8) added that R1 is new beyond N4 and L4
  for 9 ≤ n ≤ 19. R0, R1 and corollaries promoted to reviewed (single reviewer).

- **2026-11-30. /review of Attack on #171** (two fresh reviewers: mathematics; claims and labels).
  The mathematics reviewer re-derived U1 (coset Cauchy–Schwarz, K ∩ S = ∅ for odd |G|, the 2-torsion
  pairwise constraint, finiteness of W, M bounding Σ_{w∈K∖0} R_f(w) since R_f ≥ 0, the clique
  formulation including the pair w, −w), the Blichfeldt and {1, 2}-dyadic arguments and the gap
  paragraph, and found no mathematical error. The claims reviewer re-enumerated the non-cyclic
  odd-order abelian groups in U3's ranges (the list is complete). Findings:
  - W1 ("f = 1_F gives W = {0}" holds only in the odd case, and W need not be {0}): fixed; now "for
    odd |G| … every admissible W has weight 0, M = 0".
  - W2 (existence of the maximum M not stated): fixed; one may take W ⊆ {0} ∪ supp R_f, finite.
  - W3 (U1 is bounded by the least index of any K with K ∩ S = ∅, not only odd ones): rebutted, no
    change; an even-index such K projects to its odd part, so the minimum is at an odd index anyway.
  - C1 (U2 table "truth 60" for n = 6, |G[2]| ≤ 2 is shown only for cyclic groups; ℤ5×ℤ10, ℤ3×ℤ18,
    ℤ3²×ℤ6 not searched): fixed; column renamed, entry now "≤ 60 (cyclic: 60, N4; non-cyclic orders
    50, 54 not searched)", and the "exact minima are known" sentence qualified. Checked: these are the
    only non-cyclic groups with |G[2]| = 2 of order in [40, 59].
  - C2 (U2 label "exact solver optimum or bound" too strong for the n = 6 odd 400 s bound; script
    status missing in the table row and LEDGER): fixed in the section, table row and MM6.
  - C3 (Check line and chromatic numbers come from uncommitted scripts): fixed; labels say so.
  - C4 (the cyclic runs for U3, including the new n = 8 values N = 249, 251, 253, 255, have no
    committed output): fixed by saying so in the text, table row and MM6; the valid set mod 255 is
    stated as not recorded. Committing the outputs is left to a later stage.
  - C5 (U3 label hides that the non-cyclic DFS is uncommitted): fixed in the section, table row and
    MM6 ("verified" → "checked by exhaustive search").
  - C6 ("n ≤ 7" uses T4 for n ≤ 5; k = n for a general odd-order G is not in Lean): fixed;
    attribution and the label of k = n added.
  - C7 (ℤ5×ℤ15 has order 75, outside the range; the odd range starts at 77, not 76): fixed.
  - C8 (claims-table row and Attack on #23 text "numerical evidence n ≤ 5 only" are stale): fixed.
  No finding was a mathematical error. U1 promoted to [own argument, reviewed 2026-11-30]. The
  failed approaches and the gap paragraph keep [own argument, unreviewed]: the mathematics reviewer
  checked them without finding an error, but they are left unpromoted as written.

- **2026-12-02.** Reviewer-loop comment on PR #270 (sha 9469f2a).
  - Significance, "Why it matters": the posted results of Inal and Sun16z were stated without the
    table's "not re-checked" labels (MINOR): fixed; now "(not re-checked here; L3, L4)".

## Log

- **2026-11-27.** Literature + setup stage (issue #86, part of #23, branch
  `agent/min-modulus-setup`). Openness re-checked: no v3 of [Fon26]; formal-conjectures still tags
  `min_modulus` `research open` (last commit 2026-10-29); open issue #8415 and PR #8416 there
  (2026-11-27) add n = 3, 4 and a lower bound, not the full conjecture. Found prior lower-bound work
  (Inal 2^{n−1}; Sun16z 2^{n−1}(1 + Θ(1/(n^{3/2}√log n))); n ≤ 6 in Lean) that makes the paper's
  "exponential lower bound appears to be open" out of date. Numerics N1–N3: conjecture holds for
  n ≤ 5 by exhaustive search. Found that #87's bound should be N < 248, not 252.
  [numerical, Python, not Lean] P3 marked `taken (#23)` in `PROBLEMS.md`; LEDGER entry added.
- **2026-11-27.** Answered the reviewer-loop comment on PR #89 (R1, R2 in Review).
- **2026-11-27.** Issue #87: exhaustive search for n = 8 (N4, `search/min-modulus/`). No valid
  8-set mod N for 8 ≤ N ≤ 247; valid sets exist mod 248. Also least valid modulus 60, 124 for
  n = 6, 7. [numerical, exact exhaustive search; Rust, not Lean]; symmetry reduction
  [own argument, unreviewed].
- **2026-11-27.** Exhaustive search stage (issue #87, part of #23, branch
  `agent/ndesmo/min-modulus-n8`): no valid 8-set mod N for 8 ≤ N ≤ 247, and valid sets exist at
  248 (N4). [numerical, exact exhaustive search; Rust, not Lean]
- **2026-11-28.** Answered the reviewer-loop comment on PR #100 (F1–F4 in Review); search files
  moved to `search/min-modulus/`; symmetry step relabelled reviewed.
- **2026-11-28.** /attack on #88 (MM3), branch `agent/ndesmo/min-modulus-lb-attack`. No improved
  general bound; negative result with the barrier A1, the lifting lemma A2 and Corollary A2′
  (rank-2 groups beat the conjectured cyclic minimum for n not a power of 2), and numerics A3
  (`search/min-modulus/groups.py`). Proofs [own argument, unreviewed].
- **2026-11-28.** /review of Attack on #88 (M1–M8, C1–C5 in Review); gap restated; A1, A2, A2′
  relabelled reviewed 2026-11-28.
- **2026-11-28.** Answered the reviewer-loop comment on PR #116 (P1–P6 in Review).
- **2026-11-28.** /attack on #23 using cyclicity and 2-torsion, branch
  `agent/ndesmo/min-modulus-cyclic-attack`. Proved (unreviewed) T1 and T2: N ≥ 2^{n−1} + n − 1 for
  N odd, N ≥ 2^{n−1} + n − 2 for N even. No constant-factor bound. Numerics T3 (dyadic safe set for
  odd groups) and T4 (least orders for |G[2]| ≤ 2: 6, 12, 28; odd 7, 15, 31), script
  `search/min-modulus/torsion.py`. New conjecture: odd |G| needs |G| ≥ 2^n − 1. Gap refined.
- **2026-11-28.** /review of Attack on #23 (one fresh reviewer): no mathematical error, 10 wording findings, all fixed
- **2026-11-29.** Answered reviewer-loop findings F1–F3 on PR #130 (labels and one range; no mathematical change).
- **2026-11-29.** Answered reviewer-loop findings on 11b6237 (PR body range; LEDGER MM4 label synced with the notes).
- **2026-11-29.** /attack on #129 (refined gap), branch `agent/ndesmo/min-modulus-refined-gap`. Proved (unreviewed) R1: |G| ≥ 2^{n−1} + 2(k − 1) for n ≥ 4, so N ≥ 2^{n−1} + 2n − 2 (odd), 2^{n−1} + 2n − 4 (even), and Conjecture 1 for n = 4 by hand. No constant factor. Numerics R2 (anchor sets are rigid) and R3 (n = 5 dyadic clique number 25 in all boxes tried), script `search/min-modulus/dyadic.py`. Gap restated.
- **2026-11-29.** /review of Attack on #129: R1 correct, 8 findings fixed (one overclaim on R2's scope); R0, R1 promoted to reviewed.
- **2026-11-29.** Formalizer (#172): `halfline_lt/Proofs/MinModulusR1.lean` proves T1 (difference lemma, and the Count's bound k ≥ n − |G[2]| + 1), R1 (|G| ≥ 2^{n−1} + 2(k − 1) for n ≥ 4, any finite abelian G) and R1's cyclic corollary (`min_modulus_r1`, with the Statement's definition of valid). R1's rows are labelled [Lean].
- **2026-11-29.** /attack on #171 (gap after R1), branch `agent/ndesmo/min-modulus-gap-r1`. New input U1 (Cauchy–Schwarz over the cosets of the kernel lattice; unreviewed). It beats the dyadic-clique cap: odd |G| ≥ 28 (n = 5) and ≥ 54 (n = 6), and 23, 44 for |G[2]| ≤ 2 (U2, solver numerics). Odd-order conjecture checked for all odd groups for n ≤ 7 and for cyclic groups at n = 8 (U3). No general c·2^{n−1}. Gap restated as an analytic bound on U1's max-weight W.
- **2026-11-30.** /review of Attack on #171 (two reviewers): no mathematical error in U1; 11 findings (labels for uncommitted scripts and the n = 6 solver bound, U3's range and attribution, the unsearched n = 6 non-cyclic groups with |G[2]| = 2), 10 fixed, 1 rebutted. U1 promoted to reviewed.
- **2026-11-30.** Formalizer (#229): `halfline_lt/Proofs/MinModulusU1.lean` proves U1's coset Cauchy–Schwarz bound (Σ f)² ≤ |G| Σ_{w∈K} R_f(w) for f ≥ 0 finitely supported on L (`collision_bound`), K ∩ S = ∅ for odd |G| (`kernel_disjoint_S`), K ∩ D = ∅ (`kernel_disjoint_D`), and d ± d′ ∈ K for d, d′ ∈ D with 2d, 2d′ ∈ K when |G[2]| ≤ 2 (`kernel_two_torsion`). The passage to the max-weight W stays on paper. U1's row is labelled accordingly.
- **2026-12-02.** Added the three significance fields (Why it matters, Significant result, Stop when) under the Statement (#165). Judgement only; no claim or label changed.
