# Product-measure certificates (pass 1, 2026-11-30)

**Claim.** No odd L ≤ 11,486,474 admits a covering of ℤ/L by residue classes with distinct moduli
d > 1, d | L. Hence an odd distinct covering of ℤ has lcm ≥ 11,486,475 = 3³·5²·7·11·13·17.
Labels: Lemma A [own argument, unreviewed]; per-L checks [numerical: certificate checked by an
independent script]. Novelty: partly checked (see the notes, entry 1).

## Lemma A

Let L = ∏ q^{e_q} be odd, and choose integers 0 ≤ k_q ≤ e_q. Put
F_q = Σ_{j=1}^{k_q} (q−1)^{−j},  T_q = 1 + F_q + (q−1)^{−k_q} Σ_{i=1}^{e_q−k_q} q^{−i},
V = ∏_q T_q − 1 − Σ_q F_q. If V < 1, ℤ/L has no covering by distinct moduli d > 1 dividing L.

*Proof.* Suppose a covering exists; adding classes keeps it a covering, so assume every divisor
d > 1 of L is used, with class a_d. For each q build a probability measure μ_q on ℤ/q^{e_q} down
the residue tree: a node mod q^{j−1} of mass m sends its mass to its q children mod q^j; if
j ≤ k_q and the class a_{q^j} is one of the children, that child gets 0 and the other q−1 get
m/(q−1); otherwise each child gets m/q. By induction every class mod q^j has μ_q-mass at most
M_q(j) = (q−1)^{−j} (j ≤ k_q) or (q−1)^{−k_q} q^{−(j−k_q)} (j > k_q), with M_q(0) = 1, and
μ_q(a_{q^j}) = 0 for 1 ≤ j ≤ k_q. Let μ = ⊗_q μ_q on ℤ/L (CRT). A class mod d has μ-mass
∏_q μ_q(its image mod q^{v_q(d)}) ≤ ∏_q M_q(v_q(d)). The classes a_{q^j}, j ≤ k_q, have mass 0,
so the remaining classes cover a set of mass 1:
1 ≤ Σ_{d | L} ∏_q M_q(v_q(d)) − 1 − Σ_q Σ_{j ≤ k_q} M_q(j) = ∏_q T_q − 1 − Σ_q F_q = V. ∎

(k = 0 recovers Σ_{d>1} 1/d ≥ 1. The method fails for large L: T_3 → 2 and ∏(q−1)/(q−2) diverges.)

## Results

| range | odd L with σ(L) ≥ 2L | V < 1 for some k | first failure |
|---|---|---|---|
| ≤ 10⁶ | 1,996 | all | none |
| ≤ 1.2·10⁷ | 24,829 | 24,828 | 11,486,475 (V = 1.0352) |
| ≤ 10⁸ | 205,366 | 205,333 | 33 fail (11486475, 12837825, 20675655, 34459425, …) |

Max V over certified L ≤ 11,486,474: 720707/737280 ≈ 0.9775.

## Reproduce (in this folder)

- `python gen_certs.py 1.2e7 && mv certs_1.2e7.json bulk/`: writes the certificate (a list
  of [L, [[q,e,k],…]]), 1.3 MB, sha256 c78f3a56ed4aac214302cfd4939cb2fc58e1680ab96a2c6297f816b64b703eae.
- `python verify.py bulk/certs_1.2e7.json`: the independent checker (own σ sieve and factorisation,
  exact Fractions; checks completeness of the abundant list), 16 s. Result: 23,758 L, 0 missing, 0 failures.
  Rerun by the explorer on 2026-11-30, same output.
- `python lemma_check.py` (about 3 min): brute-force test of Lemma A on ℤ/L for
  L ∈ {945, 1575, 2835, 3465, 4725, 6615}. This is evidence, not a proof.
- `python gen_certs.py 1e8` (about 4 min, 11.6 MB, sha256 9779a00e…c231c231): survey only, not verified.
- Exploration: `probe.py 945` (LP dual measure; 945 dies after fixing a₃ = 0), `survey.py`,
  `prodnode.py` (an LP check that, for single prime powers, the splitting rule is the optimal measure).
