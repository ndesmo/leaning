# search/odd-covering: Erdős #7 (odd distinct covering systems)

Issue #193. Journal: `notes/odd-covering.md`.

- `lp/`: Lemma A (product measure) and certificates excluding every odd lcm ≤ 11,486,474. See `lp/SUMMARY.md`.
- `fiber/`: Lemma P (coprime-split capacity), which excludes every odd L ≤ 10⁶ except 675675. See `fiber/SUMMARY.md`.
- `distortion/`: the DLLY distortion method as exact certificates; odd ⇒ 7 | Q or 3³·5²·11·13 | Q. See `distortion/SUMMARY.md`.

Bulk outputs (`*/bulk/`) and downloaded papers are gitignored; hashes and regeneration commands are in each SUMMARY.
- `block/`: Lemma A plus independence across prime blocks (PM). Excludes every odd lcm ≤ 34,459,424; not a record. See `block/SUMMARY.md`.
- `adaptive/`: a fiberwise adaptive (DLLY-type) measure; no asymptotic gain. See `adaptive/SUMMARY.md`.
- `review/`: brute-force check of Lemma A by an independent reviewer (pass 2).
- `LITERATURE-pass2.md`: the literature as of 2026-11-30. Lemma A and its 11,486,475 wall are known, and the claimed record is 1,527,701,175 (Wu & Claude Fable 5.1, Lean).
- `omega/`: distortion certificates on finite prime support: ω(Q) ≥ 7 (unreviewed lemmas); {3..19} is stuck at 1.0026. See `omega/SUMMARY.md`.
- `core/`: reversed stage order and exact 3·5 core for 7 | Q: negative. See `core/SUMMARY.md`.
- `minmod/`: least modulus ≤ 7 by scalar distortion: negative (≈ 1.14). See `minmod/SUMMARY.md`.
- `caps/`: scalar distortion for v3 ≤ 2 ∧ v5 ≤ 1 with 7 allowed: 1.42 (negative). See `caps/SUMMARY.md`.
- `joint/`: exact joint core on ℤ/315 for the same family: ≥ 1.16 (negative). See `joint/SUMMARY.md`.
- `fourier/`: phase-free Fourier/moment bounds are much weaker than Lemma A (negative). See `fourier/SUMMARY.md`.
- `floor/`: Lemma B′ (tree/cond adaptive measure) plus a profile reduction: conditional on Lemma B′ (own argument, reviewed 2026-12-01 by two independent reviewers; not Lean), no odd covering with lcm ≤ 121,750,145,141,624 (27,887 profile certificates, independent checker). See `floor/SUMMARY.md`.
- `review6/`: the pass-6 reviewer's exact falsification tests for Lemma B′.
- `f1support/`: odd ⇒ 27 | Q or 25 | Q or ω(Q) ≥ 31 (density DP with caps; unreviewed A4-DP). See `f1support/SUMMARY.md`.
- `caps2/`: stronger cap optimisers (annealing, near-exhaustive, permuted stage order) on the 33 floor failures up to 10¹⁵: none clears; the floor is a limit of B′, not of the optimiser. See `caps2/SUMMARY.md`.
- `support/`: B′ with unbounded exponents on finite prime supports (exact tails): ω ≥ 7; 27 ∤ Q ⇒ ω ≥ 12; 25 ∤ Q ⇒ ω ≥ 11; F1 ⇒ ω ≥ 27 (support step unreviewed). See `support/SUMMARY.md`.
- `review7a/`, `review7b/`: the two independent reviewers' falsification scripts for Lemma B′ (pass 7).
- `ledger/`: where the DLLY bound loses on real near-covers (nesting at 3, not loose). See `ledger/SUMMARY.md`.
