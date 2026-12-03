# pass19_noncyclic_B: decoupling B' in Σ_H by zero patterns (non-cyclic H)

Status: written 2026-11-28 by a pass-19 subagent. Not reviewed. Everything is
[own argument, unreviewed] or [computed] unless labelled otherwise. Read with
`../pass18_noncyclic/SPEC.md`.

**Summary in one line.** B' only enters Σ_H through its zero set, so a finite list of maximal
zero patterns replaces the B' search. Every pattern class found so far, for all three non-cyclic H,
reduces Σ_H to a periodic tiling of a **cyclic** group Q × Z13 with |B0| ∈ {1, 3, 5}. If two things
hold, the non-cyclic case is settled:
- the enumeration is complete (still running, see section 5);
- those cyclic m ∈ {1, 3, 5} cases are excluded (the dependency `--aper` already had; still to be
  checked).

Neither holds yet. **The case is not settled.**

## 1. Notation

- X is the set of nontrivial Galois classes of characters of H. These are indexed by kernel
  tuples (K_3, K_5) with G_p/K_p cyclic; the code is in `common.py`. |X| = 14 for Z3²×Z25, 20 for
  Z9×Z5² and 34 for Z3²×Z5².
- For a multiset S ⊆ H, Z(S) = {kt ∈ X : Ŝ(χ_kt) = 0}. Vanishing is tested exactly, as linear
  equations over the Q-basis of Q(ζ_d).

## 2. Lemma 2 (decoupling)

[own argument]

Let ψ be given, and let A_k = {ψ_H(a) : ψ_13(a) = k} be its fibres, as multisets. Let B' ⊆ H with
|B'| = 15. Then

ψ([195]) ⊕ (B' × 0) = G  ⇔  |A_k| = 15 for all k, and A_k vanishes at every kt ∈ X \ Z(B') for all k.

*Proof.* Use Fourier analysis on G = H × Z13. The function 1_ψ * 1_{B'×0} is constant (equal to 1)
iff its transform vanishes at every nontrivial (χ, ξ). That transform is ψ̂(χ, ξ) B̂'(χ).
- For χ = 1 and ξ ≠ 1: B̂'(1) = 15 ≠ 0, so the condition is ψ̂(1, ξ) = 0 for all ξ ≠ 1. This
  means the fibre sizes are equal.
- For χ ≠ 1: either B̂'(χ) = 0, or ψ̂(χ, ξ) = Σ_k ξ(k) Â_k(χ) = 0 for all ξ. The second is
  equivalent to Â_k(χ) = 0 for all k.

Vanishing is constant on Galois classes. A tiling by a multiset forces a set, so injectivity is
implied. ∎

**Corollary.** The condition gets weaker as Z(B') grows. So Σ_H has a solution iff, for some
inclusion-maximal realizable pattern Z, a ψ exists whose fibres vanish on W = X \ Z. Here
"realizable" means Z ⊆ Z(B) for some 15-set B with 0 ∈ B.

Every pattern is inside an Aut(H)-image of a class representative. Applying the automorphism to
ψ_H turns the problem into one for the representative. That gives finitely many instances, one
per class. The class witness B can serve as the fixed B'.

## 3. Pattern enumeration (`zpat2.py`)

Each query is a CP-SAT feasibility query.
1. Ask for a pattern not contained in any Aut-image of a class already found. With `--tilecut`,
   also require a 15-set partner A such that every kt has B̂ = 0 or Â = 0, which is equivalent to
   A ⊕ B = H.
2. Extend the pattern greedily to an inclusion-maximal one.
3. Repeat until step 1 is INFEASIBLE.

When the loop ends with `--tilecut`, the zero set of every 15-set that tiles H lies inside the
Aut-image of some class. The older `zpat.py` maximises |Z| with cuts. It is correct but far
slower, and is superseded.

**Controls.** [computed, `logs/brute_pat.log` (in `outputs.tar.gz`)] `brute_pat.py` is independent: numpy FFT over
all characters, brute-force Aut(H), and every b-subset. It agrees exactly with zpat2, in class
counts and in (#zero characters, orbit size) per class:

| H | b | classes |
|---|---|---|
| Z3²×Z5 | 3 | 1 |
| Z3²×Z5 | 5 | 1 |
| Z9×Z5 | 3 | 2 |
| Z9×Z5 | 5 | 1 |
| Z2²×Z3² | 4 | 1 |
| Z2²×Z3² | 6 | 1, with 12 maximal zero sets |

`--tilecut` gives the same results on Z3²×Z5 (b = 3), Z9×Z5 (b = 3) and Z2²×Z3² (b = 6).

**Count control of the whole reduction.** [computed] `count_ctl.py` counts the prime-value
assignments ψ that admit some B'. It takes the union over all classes and all Aut-images of the
fibre-vanishing system, with no B' at all. The counts reproduce pass-18's independent brute_nc
counts:

| n | G | count |
|---|---|---|
| 6 | Z2²×Z3 | 186 |
| 6 | Z4×Z3 | 98 |
| 10 | Z2²×Z5 | 876 |
| 10 | Z4×Z5 | 348 |

### Classes for |B'| = 15 [computed]

**All runs are INCOMPLETE.** The final "no further class" query had not finished at the end of the
pass.

| H | classes found | patterns (orbit sizes) | run |
|---|---|---|---|
| Z3²×Z25 | 2 | \|Z\| = 11 of 14 (orbit 4), twice | zpat2 and the tilecut run |
| Z9×Z5² | 2 | \|Z\| = 17 of 20 (orbit 6), twice | plain zpat2 only; the tilecut run had found none yet |
| Z3²×Z5² | 1 | \|Z\| = 31 of 34 (orbit 24) | both runs |

## 4. Quotient reduction (`reduce.py`, `check_reduce.py`)

[own argument]

For a class with W = X \ Z, let K = ∩_{kt ∈ W} ker χ_kt and Q = H/K. Suppose B0 ⊆ Q has
|B0| = |Q|/15 and B̂0 = 0 on every nontrivial character class of Q that is not in W. Then the
argument of Lemma 2, run on Q × Z13, gives π∘ψ([195]) ⊕ (B0 × 0) = Q × Z13. Here π∘ψ is again
additive on exponents and injective on [195].

So a solution of that class gives a periodic m = |B0| tiling of the group Q × Z13.

Result per class found [computed by reduce.py]:

| H | class | \|K\| | Q | B0 | reduced group |
|---|---|---|---|---|---|
| Z3²×Z25 | A | 15 | Z15 | {0}, \|B0\| = 1 | Z195 |
| Z3²×Z25 | B | 3 | Z75 | {0, 3, 6, 9, 12}, \|B0\| = 5 | Z975 |
| Z9×Z5² | A | 5 | Z45 | {0, 5, 10}, \|B0\| = 3 | Z585 |
| Z9×Z5² | B | 15 | Z15 | \|B0\| = 1 | Z195 |
| Z3²×Z5² | (only class) | 15 | Z15 | \|B0\| = 1 | Z195 |

In every case Q is cyclic. The B0 shown has the required zero set because its mask polynomial is
Φ5Φ15 in Z75 and Φ3Φ15 in Z45.

**Check on real data.** `check_reduce.py` was run on the pass-18 lifted n = 105 witnesses. The
projections are injective, and an explicit B0 tiles in each case:
- Z3²×Z25 → Z75: |B0| = 5;
- Z9×Z5² → Z45: |B0| = 3;
- Z3²×Z5² → Z15: |B0| = 1.

The aperiodic n = 30 witness has K = 0, so it does not reduce. As expected, the reduction is not
vacuous.

**Consequence (conditional).** Suppose the class lists above are complete. Then every non-cyclic
m_π = 15 solution at n = 195 projects to a tiling of Z195, Z585 or Z975 with |B0| = 1, 3 or 5. These
are the m_π ∈ {1, 3, 5} situations that pass-13 Prop 1, CCP/FP90 and the (b_1) NONEs exclude; this
is the same dependency SPEC.md gives for `--aper`. **The parent must check** that those exclusions
cover these exact groups and sizes |B0|. An exclusion for arbitrary B0 of that size suffices. The
reduced tiling has B0 = the given set, which is a special case.

## 5. The fixed-pattern ψ solver (`psisolve.py`) and controls

`psisolve.py` encodes Lemma 2 directly in CP-SAT:
- integer prime coordinates and modular sums;
- fibre-size equalities;
- for each kt ∈ W, linear equations on the counts over Z13 × Z_d;
- a redundant AllDifferent.

**Symmetry.** ψ_13(2) ∈ {0, 1}, since Aut(Z13) acts on ψ_13 and the constraints are symmetric in
the fibres. ψ_H(2) runs over orbit representatives of Stab(Z) ≤ Aut(H), which is sound because
fibre vanishing on a Stab-invariant W is preserved by σ∘ψ_H.

**Controls.**
- n = 6 on Z2²×Z3: 3 SAT tasks. All 3 witnesses pass `../pass18_noncyclic/check_nc.py` (X = 500).
- The count controls above pass.
- **Positive control at n = 105 FAILED to finish.** Z3²×Z25, class containing the lifted witness,
  task ψ(2) = (0, 0, 0, 1): UNKNOWN after 300 s with 2 workers. Other tasks: UNSAT in 1–6 s for
  ψ_H(2) of small order, and UNKNOWN after 120 s otherwise (`logs/c105_*.log` (in `outputs.tar.gz`)).

So the CP-SAT ψ solver is no stronger than ncsat in practice. **No n = 195 ψ runs were made**, and
there is no n = 195 UNSAT, SAT or NONE claim. The quotient reduction in section 4 replaces it.

## 6. Still running (detached, 5 cores in total) and how to resume

```
# from this directory; not resumable mid-run (restart re-finds the classes in seconds, then
# re-poses the final completeness query). Each run rewrites pat/<H>.json after every class
# ("complete": false) and at the end ("complete": true); the final log line is "DONE classes=..".
python -u zpat2.py 3,3,25,13 15 --tilecut --workers 2 --out pat/3x3_25.json  > logs/zpat3_3x3_25.log 2>&1
python -u zpat2.py 9,5,5,13 15 --tilecut --workers 1 --out pat/9_5x5.json    > logs/zpat3_9_5x5.log 2>&1
python -u zpat2.py 3,3,5,5,13 15 --tilecut --workers 2 --out pat/3x3_5x5.json > logs/zpat3_3x3_5x5.log 2>&1
python reduce.py pat/<H>.json        # the quotient reduction per class
```

`pat/9_5x5.json` (in `outputs.tar.gz`) currently holds the plain zpat2 partial result, with 2 classes. The tilecut run
overwrites it once it finds its first class.

## Other reproduction commands

```
python brute_pat.py 3,3,5 3 ; python zpat2.py 3,3,5,7 3 --nopartner --out tmp/s.json ; python pat_summary.py tmp/s.json
python count_ctl.py 2,2,3 6 tmp/p_2,2,3.json        # after: python zpat2.py 2,2,3 2 --out tmp/p_2,2,3.json
python psisolve.py 2,2,3 6 tmp/p22.json 0 --outdir tmp/o6 ; python ../pass18_noncyclic/check_nc.py tmp/o6/wit_task_3.txt 500
python check_reduce.py ../pass18_noncyclic/wit/lift_3x3_25.txt
python whichcls.py ../pass18_noncyclic/wit/lift_3x3_25.txt pat/3x3_25.json
```

`../pass18_noncyclic/wit/` is packed in `../pass18_noncyclic/cited.tar.gz` (issue #180); unpack it
first, from the repository root: `tar xzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz`.

## Files

- `common.py`: groups, character classes, exact vanishing, and the Aut action.
- `zpat.py`: the old, slow enumerator.
- `zpat2.py`: the pattern enumerator.
- `brute_pat.py`: the independent brute-force check.
- `pat_summary.py`: per-class summary of a pattern file.
- `count_ctl.py`: the count control of the reduction.
- `psisolve.py`: the fixed-pattern CP-SAT solver.
- `reduce.py`, `check_reduce.py`: the quotient reduction and its check on witnesses.
- `whichcls.py`: which class a witness's B' pattern falls in.
- `pat/`: the class files.
- `logs/`, `out/`, `tmp/`: logs, solver output and control artefacts.

## Verdict

The non-cyclic case is **not settled**. It is reduced, conditionally, to known cyclic cases. What
remains:
1. Completeness of the class lists. The `--tilecut` runs must print DONE. An independent check
   would also help, for example a structural proof that every tile B' of these H has the zero set
   of a K-periodic or quotient type.
2. A check that the m ∈ {1, 3, 5} exclusions cover Z195, Z585 and Z975 with |B0| = 1, 3, 5.
3. Optionally, a review of Lemma 2 and the quotient lemma.

No search at n = 195 was run in this pass.
