# pass21_lemmad75: complete numerical check of Lemma D at d = 75, with d = 15 and d = 45 as controls

Status: written 2026-11-29 by a pass-21 subagent. **Not reviewed.** This checks Lemma D of
`../pass20_noncyclic/README.md` §2.

**Lemma D.** Let d = a·b with (a, b) ∈ {(3, 5), (9, 5), (3, 25)}, and let c: Z_d → Z_{≥0} with
Σc = 15. If c(ζ_d) := Σ_t c_t ζ_d^t = 0, then c vanishes at the order-a character or at the
order-b character. Equivalently, Φ_d | c(x) implies Φ_a | c(x) or Φ_b | c(x), with exponents read
mod d.

Pass 20 confirmed d = 15 and d = 45 with CP-SAT feasibility models. At d = 75 the result was UNKNOWN.

## Result

[numerical: two independent programs, own code, they share no code]

Both programs enumerate the full set Sol(d, s) = {c ∈ Z_{≥0}^d : Σc = s, Φ_d | c}. Each solution is
then tested exactly for vanishing at the order-a and order-b characters.

| d | s | #Sol (M1 = M2) | nonvanishing at a | at b | at **both** (counterexamples) |
|---|---|---|---|---|---|
| 15 | 15 | 135 | 9 | 125 | **0** |
| 45 | 15 | 11 790 | 162 | 11 385 | **0** |
| 75 | 15 | 119 430 | 555 | 118 750 | **0** |
| 15 | 8 (control) | 15 | 15 | 15 | 15 |
| 45 | 8 (control) | 135 | 135 | 135 | 135 |
| 75 | 8 (control) | 375 | 375 | 375 | 375 |
| 15 | 30 (control) | 2 153 | 1 152 | 2 125 | 1 125 |

- **Agreement.** For every (d, s) in the table, the sorted solution lists written by M1 and M2 are
  byte-identical (`cmp`). The SHA-256 prefixes are in the logs. For d = 75, s = 15 the hash is
  2655e926a4523d02 from both programs.
- **Lemma D holds at d = 15, 45 and 75**, because the "both" column is 0.
- **Negative controls.**
  - Changing the hypothesis to s = 8 = 3 + 5 or s = 30 = 3·5 + 5·3 gives counterexamples, and both
    checkers find them.
  - Dropping one alternative also fails. "Φ_d | c ⇒ vanishes at a" has 555, 162 and 9 exceptions,
    and "⇒ vanishes at b" has 118 750, 11 385 and 125.
- **Cross-check against de Bruijn structure.** The counts match a nonnegative-coset prediction. The
  multisets are sums of x cosets of the order-3 subgroup and y cosets of the order-5 subgroup with
  3x + 5y = 15, minus double counts, which are the cosets of the order-15 subgroup.
  - d = 75: C(29, 5) + C(17, 3) − 5 = 118 755 + 680 − 5 = 119 430.
  - d = 45: C(19, 5) + C(11, 3) − 3 = 11 790.
  - d = 15: C(9, 5) + C(5, 3) − 1 = 135.

  This is only a cross-check. Neither program assumes it.

## Methods

**M1, `m1_cpsat.py` (CP-SAT 9.15).**
- Variables: c_t ∈ [0, s] with Σc = s, plus the 40 linear equations c(x) mod Φ_75 = 0. Φ_n is
  built by its own exact integer division.
- Cubes: the mod-3 projection (n0, n1, n2), giving 136 cubes. At d = 75 the balanced cube (5, 5, 5)
  is split further by the mod-5 projection, giving 3 876 sub-cubes. The cubes partition the space.
- Each cube is solved with `enumerate_all_solutions` on 1 worker, using a pool of 4 processes.
- Every cube ended OPTIMAL or INFEASIBLE, so the search was exhausted ("non-exhausted cubes none").
- Every returned solution is re-checked for Φ_d | c, and the vanishing tests at a and b use the
  same own polynomial code.
- d = 75 took 31 min of wall time on a loaded machine. Pass 20's attempt was UNKNOWN because it ran
  as one feasibility model.

**M2, `m2_enum.py` (pure Python plus sympy; no CP-SAT or ILP).** Write Z_d = Z_p × Z_q by CRT, with
inner prime p and outer q = r^k: (p, q) = (3, 5), (5, 9) and (3, 25).
- **Step A, exact linear algebra over Q (sympy).** It verifies K = S, where:
  - K = {c : Φ_d | c};
  - S = {c : c(x, y) − c(0, y) depends only on y mod q/r}.

  The check is dim K = dim S, with values 7, 21 and 35, together with basis(S) ⊆ K. Output:
  "K = S: True" for all three d.
- **Step B.** Every c ≥ 0 in S has a unique form c(·, y) = v_{y mod q/r} + m_y·(1, …, 1) with
  m_y = min_x c(x, y) and min v_ρ = 0. All of these with total s are enumerated directly.
- **Step C.** Each c is re-tested from the definition using sympy remainders mod Φ_d, Φ_a and Φ_b.

Caveat on independence. M2's Step A is the same structural fact as steps 2–4 of the pass-20 proof,
but here it is checked by machine linear algebra and not assumed. M1 uses no structure at all. The
solution sets agree exactly, so neither program's completeness rests on the other's.

## Hand re-derivation [own argument, unreviewed]

I re-derived the pass-20 proof step by step and agree with it. The key points:

1. With ζ_d = ω·θ (CRT), [Q(ζ_d) : Q(ω)] = φ(q). So Φ_q is the minimal polynomial of θ over Q(ω).
   Then Φ_q(x) = Φ_r(x^{q/r}) divides Σ_y D_y x^y, where D_y = Σ_x c(x, y) ω^x ∈ Z[ω].
2. Since the degree is less than q, D_y depends only on y mod q/r.
3. The kernel of Z^p → Z[ω] is Z·(1, …, 1). So the columns in one class differ by constants, which
   gives c(·, y) = v_ρ + m_y·1 with v_ρ ≥ 0 and m_y ≥ 0.
4. Hence 15 = r·V + p·M. Inner nonvanishing forces V ≥ 1. Outer nonvanishing forces M ≥ 1: if
   M = 0, the line sums are constant on the classes ρ, so Φ_q divides them.
5. 5V + 3M = 15 and 3V + 5M = 15 have no solution with V, M ≥ 1.

Step 4 of the pass-20 proof (the kernel is Z·1, not just Q·1) is what makes m_y an integer. Step A
of M2 confirms the rational version. For d = 45 the inner group is Z5 and the outer group is Z9.
"Inner" is then the order-5 character, which is b, so the roles swap as the pass-20 README says.

The same argument does not apply to d = 225 = 9·25, because neither factor is prime. Pass 20
correctly excludes that case. **Verdict:** I believe the pass-20 argument for Lemma D is correct,
and the numerics above now confirm it at all three d values.

## Reproduction (from this directory; Python 3.12, ortools 9.15, sympy 1.14; 4 cores at most)

```
python m1_cpsat.py 15 15 4; python m1_cpsat.py 45 15 4; python m1_cpsat.py 15 8 4   # > m1_d15_d45.log, seconds
python m1_cpsat.py 75 15 4                                                         # > m1_d75_s15.log, ~31 min
python m2_enum.py 15 15; python m2_enum.py 45 15; python m2_enum.py 15 8; python m2_enum.py 15 30  # > m2_d15_d45.log
python m2_enum.py 75 15                                                            # > m2_d75_s15.log, ~5 min
python m1_cpsat.py 75 8 4; python m2_enum.py 75 8; python m1_cpsat.py 15 30 4; python m1_cpsat.py 45 8 4; python m2_enum.py 45 8   # > controls.log
for f in sols_m1_*; do cmp $f ${f/m1/m2} && echo "$f identical"; done
```

Both programs write `sols_m{1,2}_d{d}_s{s}.txt`. The two d = 75, s = 15 lists, about 17 MB each,
were deleted after `cmp` reported them identical. Regenerate them with the commands above, and
compare the hash 2655e926a4523d02 printed in both logs.
