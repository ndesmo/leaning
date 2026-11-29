# Pass 20: closing gap 1 (G2 at Z225)

## What Theorem 4 needs

Theorem 4 (`../pass18_thm4/THEOREM4.md`) uses Prop G2 only at N = 225, in §5.1 and §5.3(a). There
it needs exactly the following statement (the referee states it the same way, `../pass19_review/REFEREE_THM4.md` §3):

> **(G2-225)** There are no A, C ⊆ Z225 with |A| = |C| = 15, A ⊕ C = Z225, and both A and C
> aperiodic.

"Aperiodic" means X + g ≠ X for every g ≠ 0. Since Z225 is cyclic, this is the same as X + 75 ≠ X
and X + 45 ≠ X.

Before this pass, (G2-225) rested only on the §4 proof. That proof reduces to G1 through CM
Lemma 2.4 (Sands). This pass adds a direct check of (G2-225) by two independent programs. Neither
program uses CM Lemma 2.4, CM Theorem B2, or Sands.

## Ingredients of the direct check

**Lemma M (multiplier lemma for units)** [own argument, unreviewed; the standard argument of
Tijdeman / Sands]. If A ⊕ C = Z_N and u is a unit mod N, then uA ⊕ C = Z_N.

*Proof.*
1. First let ℓ be a prime with ℓ ∤ N. Write A(x), C(x) for the indicator polynomials, and work
   mod x^N − 1. Put S(x) = 1 + x + … + x^{N−1}. Then A(x)C(x) ≡ S(x).
2. x^k S(x) ≡ S(x) mod x^N − 1, so F(x)S(x) ≡ F(1)S(x) for every polynomial F.
3. In F_ℓ[x], A(x)^ℓ = A(x^ℓ) (Frobenius). Hence, mod (ℓ, x^N − 1),
   A(x^ℓ)C(x) ≡ A(x)^{ℓ−1}·A(x)C(x) ≡ A(x)^{ℓ−1}S(x) ≡ |A|^{ℓ−1}S(x).
4. |A| divides N, so ℓ ∤ |A|. By Fermat, |A|^{ℓ−1} ≡ 1 mod ℓ, so the right-hand side is S(x).
5. Reduced mod x^N − 1, A(x^ℓ)C(x) has coefficients r_z = #{(a, c) : ℓa + c ≡ z}. These are
   nonnegative integers with Σ r_z = |A||C| = N.
6. Every r_z ≡ 1 mod ℓ, so every r_z ≥ 1. Since there are N of them summing to N, all r_z = 1.
7. ℓ is a unit, so a ↦ ℓa is injective and ℓA is a set with |ℓA| = |A|. Hence ℓA ⊕ C = Z_N.
8. Now let u be any unit. Choose a positive representative of u. All its prime factors are coprime
   to N, so apply step 7 once per prime factor. ∎

[numerical: `lemmaM_check.py`] Lemma M holds on all 1224 factorizations of Z_N with N ≤ 16 (with
0 ∈ A ∩ C). It also holds on the Z72 and Z225 pairs listed in the script. The non-unit control
u = 2 in Z4 fails, as it should.

**Consequence (T).** Suppose A ⊕ C = Z_N. Then for each divisor g < N of N, A − A and C − C do not
both contain an element x with gcd(x, N) = g.
- *Proof.* Two elements of Z_N with the same gcd with N differ by a unit factor. So if d ∈ A − A and
  ud ∈ C − C with d ≠ 0, then uA ⊕ C fails to pack, contradicting Lemma M.
- The literature has this "divisor" form of the tiling criterion, attributed to Sands. Łaba–Londner
  (arXiv:2106.14044, §2.3) state it verbatim as "A theorem due to Sands [38] states that
  A⊕B=ℤ_M if and only if A,B⊂ℤ_M are sets such that |A||B|=M" and "Div(A)∩Div(B)={M}".
  [paper: Łaba–Londner, arXiv:2106.14044 §2.3, quoted by the fetch agent; reference [38] itself was
  not seen]
- We use only the "only if" direction, which is proved above.

**Signature split** [own argument, unreviewed; the same as the pass-19 referee's, REFEREE_THM4 §3].
1. For m ∈ {3, 9, 5, 25}, Φ_m divides A or C (E0).
2. Φ_r and Φ_{r²} cannot both divide X, since then r² | |X| = 15.
3. Swapping A and C if necessary, assume Φ_3 | A. Then exactly one of the following holds:
   - **s1:** Φ_3, Φ_5 | A and Φ_9, Φ_25 | C;
   - **s2:** Φ_3, Φ_25 | A and Φ_9, Φ_5 | C.
4. For a prime power m = r^k, Φ_m | X holds iff the residue counts of X mod m are constant on cosets
   of (m/r)Z_m. (Over Q, the kernel of Σ n_i ζ_m^i is spanned by the shifts of Φ_m.)

**Cubes** (used only in program 1).
- In s1, the counts of C mod 9 are (x_0, x_1, x_2) repeated, with Σx = 5. The counts of C mod 25 are
  (y_0, …, y_4) repeated, with Σy = 3. A has 5 elements in each class mod 3 and 3 in each class
  mod 5.
- In s2, the vector x belongs to C mod 9 and the vector y to A mod 25.
- *Symmetry used.* Translate the factor that carries each vector; translations of A and of C are
  independent. Multiply both A and C by a unit; by CRT, Z225* → Z3* × Z5* is onto.
- Together these act on (x, y) as AGL(1,3) × AGL(1,5). This leaves 5 × 3 = 15 orbit
  representatives per case, so 30 cubes in total. They are listed by `python z225cube.py 225 list`.
- Program 1 does not fix 0 ∈ A ∩ C. The translations are used up by the normalization of x and y.

## Programs (no shared code)

1. **`z225cube.py`** (pysat + CaDiCaL 1.5.3).
   - Encoding: cardinalities (sequential counter); (T) via class flags, which implies packing;
     redundant covering; aperiodicity (X + 75 ≠ X, X + 45 ≠ X); exact residue counts per cube.
   - Every SAT model is re-verified by direct summation.
   - `run_cubes.sh` runs all 30 cubes.
2. **`indep_cpsat.py`** (OR-tools CP-SAT 9.15).
   - Written separately with a different encoding: exact cover by reified products, with
     `AddExactlyOne` for each z; (T) via class flags; aperiodicity.
   - The Φ_m conditions are imposed as linear equalities of residue counts. There are **no cubes and
     no symmetry reduction** beyond 0 ∈ A ∩ C and Φ_3 | A.
   - SAT models are re-verified.

Neither program imports the other, goodcheck.py (pass 19), or any pass-18 code.

## Results

[numerical: two independent programs]

| check | result |
|---|---|
| program 1, s1, 15 cubes | all UNSAT, 0.2–2.8 s each (`out/s1_*.out`) |
| program 1, s2, 15 cubes | all UNSAT, 0.4–15.4 s each (`out/s2_*.out`) |
| program 2, s1 (no cubes) | INFEASIBLE, 582.7 s, 2 workers (`out/cpsat_s1.out`) |
| program 2, s2 (no cubes) | INFEASIBLE, 289.6 s, 3 workers (`out/cpsat_s2.out`) |

**Controls** (each must come out SAT, and each model is re-verified):

| control | result |
|---|---|
| `python z225cube.py 72 ctl 6 12`: Z72 is not good (de Bruijn), with (T) on | SAT 1.6 s, both factors aperiodic, re-verified |
| `DROP=C python z225cube.py 225 s1 0`: Z225 with C's aperiodicity dropped | SAT 0.2 s: A = [0..14], C = 15Z225 |
| `DROP=AC python z225cube.py 225 s2 0` | SAT 0.2 s, re-verified factorization |
| `python indep_cpsat.py 72 ctl72 4 300` | FEASIBLE 149 s, both factors aperiodic, re-verified |
| `python indep_cpsat.py 225 s1dropC 4 600` | FEASIBLE 360 s, C = 15Z225, A aperiodic, re-verified |
| Z36 (p, q) = (2, 3), the true statement: `python z225cube.py 36 s1/s2 i` and `plain`; `python indep_cpsat.py 36 s1/s2/plain` | all UNSAT / INFEASIBLE (< 1 s), agreeing with the pass-14/17 Z36 enumerations |

The (T) constraint is what makes Z225 tractable. Z36 `plain` takes 0.2 s with (T), compared with
25 s for goodcheck.py without it. The pass-19 runs without (T) timed out after 2400 s at Z225.

## Reproduction

From this directory (Python 3.12, python-sat 1.9.dev25, ortools 9.15):
```
python z225cube.py 225 list
JOBS=4 ./run_cubes.sh                       # 30 cubes, ~1 min total; outputs in out/
grep -c "^UNSAT" out/s[12]_*.out             # every file: 1
python indep_cpsat.py 225 s1 2 2400         # INFEASIBLE ~10 min
python indep_cpsat.py 225 s2 3 2400         # INFEASIBLE ~5 min
python lemmaM_check.py 16                   # ~2 min
# controls
python z225cube.py 72 ctl 6 12 ; DROP=C python z225cube.py 225 s1 0 ; DROP=AC python z225cube.py 225 s2 0
python indep_cpsat.py 72 ctl72 4 300 ; python indep_cpsat.py 225 s1dropC 4 600
```
Exit codes: 0 = UNSAT/INFEASIBLE, 10 = SAT with a re-verified model.

## Literature status

[paper: Coven–Meyerowitz, arXiv:math/9802122, Lemma 2.4] The fetch agent quoted it verbatim:
"Let A⊕C=ℤ be a tiling of period n such that A is finite, 0∈A∩C, and n has one or two prime
factors. Then there is a prime factor p of n such that either A⊂pℤ or C⊆pℤ." CM attribute this
as "essentially Theorem 4 of [San]", where [San] is Sands, "On Keller's conjecture for certain cyclic
groups", Proc. Edinburgh Math. Soc. (2) 22 (1977) 17–21.

Łaba–Londner (arXiv:2106.14044, introduction) give the same containment form: "in any tiling
A⊕B=ℤ_M with M divisible by at most 2 primes, at least one of A and B must be contained in pℤ_M
for some prime p|M."

**Not obtained:** a verbatim source for "Z_{p²q²} is a good (Hajós) group" in the periodic form,
whether Sands 1957 (Acta Math. Hungar. 8) or the Szabó–Sands book. The literature route (a) is
therefore only the containment lemma, and that lemma is what the §4 proof already uses. It is not an
independent check.

## Verdict

[numerical: two independent programs, plus own argument, unreviewed (Lemma M, the signature split,
the cube symmetry)]

(G2-225) holds. Gap 1 is closed computationally, by two programs that share no code and use no
CM/Sands input. Their only theoretical inputs are:
- Lemma M (proved above, and numerically sanity-checked);
- the signature split (elementary, and the same as the referee's);
- for program 1 only, the AGL × AGL cube symmetry. Program 2 does not need it.

The UNSAT answers carry no proof certificates (no DRAT was emitted). The independence comes from the
two encodings and solvers, plus the SAT controls.
