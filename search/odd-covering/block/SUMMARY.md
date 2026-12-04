# Block / measure-valued product certificates (pass 2, 2026-11-30)

**Claim.** No odd L ≤ 34,459,424 admits a covering of ℤ/L by distinct moduli d > 1 with d | L.
So an odd distinct covering has lcm ≥ 34,459,425 = 3⁴·5²·7·11·13·17. Lemma A alone gives
11,486,475. Up to 10⁸, 4 L are not excluded; up to 10⁹, 65.

Labels: lemmas B0, PM and the flat block lemma [own argument, unreviewed]; per-L checks
[numerical: certificate checked by an independent script, exact Fractions].

**Novelty: this bound is not a record.** See `../LITERATURE-pass2.md`. Wu & Claude Fable 5.1
(GitHub rw762-sketch/Open-Math-problem, Nov 2026) claim a kernel-checked lcm ≥ 1,527,701,175.
PM is the measure analogue of `../fiber` Lemma P.

## Method (proofs in `ARGUMENT.md`)

Lemma A's measure μ = ⊗μ_q is a product, so lemmas on blocks of primes combine:
- **B0.** Lemma A applied to a block X: μ(U_X) ≥ 1 − s_X.
- **PM.** For X = A ⊔ N: μ(U_X) ≥ ν_Aν_N − G_A(ν_A)·G_N(ν_N), where
  G_Y(t) = Σ_{d | L_Y, d > 1} min(t, m(d)) and m(d) = ∏ M_q(v_q(d)).
- **Certificate.** A k-vector and a binary split tree, with B0 at the leaves and PM at the
  internal nodes. Every node must be positive.

The flat block lemma (independence of the pure-block unions) is a corollary. It is weak: it
certifies 10 of the 33 Lemma-A failures ≤ 10⁸ and does not move the first failure. The gain comes
from the caps min(t, m(d)) on the heavy small moduli.

| range | odd abundant L | excluded by Lemma A | excluded by PM | not excluded |
|---|---|---|---|---|
| ≤ 34,459,424 | 71,201 | 71,198 | 3 | 0 |
| ≤ 10⁸ | 205,366 | 205,333 | 29 | 4 |
| ≤ 10⁹ | 2,048,662 | 2,048,201 | 396 | 65 |

The 4 survivors ≤ 10⁸ are 34459425, 38513475, 80405325 and 89864775.

## Reproduce (in this folder)

- `python ../lp/gen_certs.py 1e8`, then `python sweep.py 1e8 ../lp/bulk/certs_1e8.json` (13 s).
- `python sweep.py 1e9` (18 min).
- `python verify_block.py bulk/certs_pm_1e8.json`: the independent verifier. It checks up to
  34,459,424 (13 s); add `1e8` to check up to 10⁸ (62 s).
- `python verify_block.py bulk/certs_pm_1e9.json 1e9` (8 min).
- `python brute_check.py` (2 min): 2,568 inequalities on six small L, 0 violations. This is
  evidence, not proof.

Certificates (in `bulk/`, gitignored):
- `certs_pm_1e8.json`: 11.6 MB, sha256 66dbffaa4738d9ecdae5f60033128be79ed12bc80c0e14be256c1c6777026606.
- `certs_pm_1e9.json`: 123 MB, sha256 3dc576ca78cea252c87d6ffec141616d9751ea8f0ca2faf931f0d8611170633d.
