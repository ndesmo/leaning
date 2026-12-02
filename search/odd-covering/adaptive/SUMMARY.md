# Fiberwise adaptive measure (pass 2, 2026-11-30)

**Verdict.** This is the DLLY distortion method in another shape. It beats Lemma A but does not
change the asymptotics.

## Definition

- Order the primes increasingly and draw x_q one prime at a time.
- A class a_{m·p^l} with m | L_{<p} is *active* in a fiber if the prefix of x lies in its class
  mod m. In that fiber it acts as a pure class mod p^l.
- **Tree scheme.** The p-tree uses caps c_{p,l}. At each node it zeroes c children, active ones
  first, and gives the rest mass/(p − c). So M_p(l) = ∏_{i ≤ l} 1/(p − c_{p,i}).
- **Other schemes.** DLLY distortion (δ) is also allowed at each prime, and conditioning for the
  first prime.

## Lemma B [own argument, unreviewed]

Let V_adapt = Σ_p S_p, where:
- for the tree scheme, S_p = Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+;
- for DLLY, S_p = (1−δ)^{−1}·E(w_p·D_{<p} − δ)_+;
- here D_{<p} = ∏_{q<p}(1 + T_q), with the T_q independent and P(T_q ≥ l) = M_q(l).

If V_adapt < 1, ℤ/L has no covering by distinct moduli. The proof needs DLLY Thm 2.6 (convex
comparison) with general nonincreasing M_q, the same adaptation as `../distortion/METHOD.md` §2.2
(unreviewed).

Sanity checks:
- With all caps 1, it reduces to Lemma A.
- For even L that do have distinct coverings (12, …, 144), min V ≥ 1 [numerical].

## Numbers [numerical: exact rationals, `crit.py`]

| L | Lemma A | tree only | DLLY + cond | hybrid |
|---|---|---|---|---|
| 945 | 0.4427 | 3/16 | 23/196 | 3/28 |
| 11,486,475 | 1.0352 | 0.617 | 0.574 | 0.5605 |

- All 33 Lemma-A failures ≤ 10⁸ have V_adapt ≤ 0.6597 (worst L = 80,405,325; `fail_check.py`).
  There is no independent verifier yet, so this is not certified.
- V_adapt rises above 1 at L ≈ 10¹⁵–10²⁸, depending on the shape of L (`growth.py`). With
  unbounded exponents, the sum over primes ≤ 2000 is about 5 (`asym.py`).
- So the method cannot settle the problem. It is DLLY's own obstruction.

## Reproduce (in this folder)

- `python crit.py 3^3 5^2 7 11 13 17`
- `python soundness_even.py` (1 min)
- `python sim.py 3^3 5^2 7 200`: adversarial a_d, measured mass vs. the bound.
- `python fail_check.py 1e8` (5 min)
- `python growth.py 17,23,29,31,37 tree+dlly+cond A B`
- `python asym.py 2000`
