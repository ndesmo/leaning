# B′ on finite prime supports with unbounded exponents (pass 7, 2026-12-01)

**Idea (radical, new).** Apply Lemma B′ (`../floor/SUMMARY.md`) with every exponent unbounded on
a finite prime support S. The masses decay geometrically, so V_∞(S) converges. If V_∞(S) < 1,
that single certificate excludes every odd covering whose lcm has all its primes in S.

## Results

All results rest on Lemma B′ [own argument, reviewed 2026-12-01] and on the support argument
below [own argument, unreviewed]. The numbers are [numerical: exact rationals, checked by an
independent script]. Nothing from DLLY, Schroeder, Gokalp or the A3/A4-DP lemmas is used.

| statement | worst certified V_∞ | next K fails at |
|---|---|---|
| ω(Q) ≥ 7 | 0.91463 on {3..17} (10123552563977963/11068417920000000) | {3..19}: 1.02831 |
| 27 ∤ Q ⇒ ω(Q) ≥ 12 | 0.97488 | 1.00727 |
| 25 ∤ Q ⇒ ω(Q) ≥ 11 | 0.96093 | 1.01019 |
| 27 ∤ Q and 25 ∤ Q ⇒ ω(Q) ≥ 27 | 0.99376 | 1.00299 |

- **ω ≥ 7 is a dead end as a general ω bound.** It only re-proves pass 3's ω ≥ 7, this time
  without DLLY, and it is below Schroeder's claimed 9. {3..19} stays at 1.028 after coordinate
  descent, 200 random restarts, and all 120 orders of the primes after 5.
- **27 ∤ Q ⇒ ω ≥ 12 and 25 ∤ Q ⇒ ω ≥ 11.** Each beats Schroeder's ω ≥ 9 under one hypothesis,
  using B′ alone. Since DLLY prove 45 | Q, the case 27 ∤ Q is the case 9 ‖ Q. No literature
  search has been done on these two statements yet.
- **F1 ⇒ ω ≥ 27** (F1 is 27 ∤ Q and 25 ∤ Q). This is weaker than R6's 31, but it needs only B′,
  where R6 needs DLLY plus A3/A4-DP.

## Support argument [own argument, unreviewed]

1. **Masses at every level l ≥ 1.**
   - Tree: M(l) = ∏_{j≤l} 1/(p − c_j), with a constant tail cap c^∞ ≤ p − 2 for l > J.
   - Cond (first slot only): M(l) = p^{−l}/(1 − 1/(p−1)). Since w_E < 1/(p−1), this dominates
     every cond mass with finite exponent E.
2. **The bound.** V_∞ = Σ_i Σ_{l≥1} M_i(l)·E(D_i − c_{i,l})_+, where D_i = ∏_{j<i}(1 + T_j) and
   P(T_j ≥ t) = M_j(t).
3. **Domination.** Let L = ∏ p^{E_p}, and take a covering with lcm Q | L that satisfies the caps.
   Then V(L) ≤ V_∞, because its masses are ≤ M (and zero above E_p), and V is nondecreasing in
   the survival vectors. A prime of S that does not divide Q is the case E_p = 0.
   - **This step needs review.** Monotonicity has to hold uniformly in the exponents. The
     vectors that are zero above E_p are valid (nonincreasing) survival vectors.
4. **From ω to slots.**
   - With no caps, q_i ≥ p_i and M decreases in the prime. So the first k odd primes dominate
     every Q with ω ≤ k: a shorter Q is a prefix, and a prefix has smaller V.
   - With caps, split by whether 3 and 5 divide Q:
     - 27 ∤ Q gives [3:2, 5, 7, …] and [5, 7, …];
     - 25 ∤ Q gives [3, 5:1, 7, …] and [3, 7, 11, …] (a lone 5 sits in slot 3's place);
     - F1 gives four cases.

**The tail is exact, not just bounded.**
- The level sum has the closed form Σ_{l>J} M(l) = M(J)/(p − c^∞ − 1).
- E(D − c)_+ = ED − c + Σ_{v<c}(c − v)·P(D = v). Here ED = ∏_j(1 + Σ_l M_j(l)) in closed form,
  and P(D = v) for v < c is a finite sum.
- So V_∞ is an exact rational with no truncation error. `trunc_test.py` shows the finite
  profiles (E, …, E) rising to V_∞ and never going above it.

## Certificates and checker

The certificates are in `certs/`:
- `c_k6.json` (ω ≥ 7);
- `c_T27k11.json` and `c_N3k11.json` (27 ∤ Q);
- `c_T25k10.json` and `c_N5k10.json` (25 ∤ Q);
- `d_F1k26.json`, `d_Bk26.json`, `d_Ck26.json` and `d_Dk26.json` (F1).

`check.py` shares no code with `vinf.py`, `fastopt.py` or `sweep.py`.
- It rebuilds the masses from the definition.
- It computes P(D = v) by a memoised backward recursion, where the search uses a forward
  convolution.
- It enforces the legality rules: cond only in the first slot, caps ≤ p−1, tail cap ≤ p−2, and
  increasing odd primes as slots.
- With `--claim`, it builds the case lists itself.

## Reproduce (in this folder)

- **Check (seconds).**
  - `python check.py certs/*.json` prints ALL OK.
  - `python check.py --claim omega 7 certs` prints OK, and so do the claims `27 12`, `25 11` and
    `F1 27`. The claims `omega 8` and `27 13` print NOT ESTABLISHED. The explorer re-ran these
    on 2026-12-01.
- **Search.**
  - `python sweep.py k 3 8 OUT`, and likewise with `T27k`, `N3k`, `T25k`, `N5k`, `F1k`, `Bk`,
    `Ck` and `Dk`.
  - `python direct.py F1k=26 bulk/certs_all/c_F1k19.json out.json 12` (about 6 min).
  - `python opt2.py T27k=12 150`.
- **Sanity.**
  - `python trunc_test.py certs/c_k6.json`.
  - `python even_sanity.py`: {2,3} and {2,3,5}, which carry real coverings, give V_∞ ≥ 1. This
    is a weak test.
- `perm_k7.py` is exploratory only: B′ as stated uses increasing order.
