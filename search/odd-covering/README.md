# search/odd-covering: Erdős #7 (odd distinct covering systems)

Issue #193. Journal: `notes/odd-covering.md`.

**What this computes.** Erdős #7 asks whether a covering system of ℤ with distinct moduli > 1 can
have all moduli odd. Every tool here proves *lower bounds* on what such a covering would need:
a measure on ℤ/L is built so that each congruence class removes a bounded amount of mass; if the
total removable mass V is < 1, no covering of ℤ/L exists. The certificates are exact rationals,
and each is checked by an independent script that shares no code with the search.

## Main results

Labels as in `LEDGER.md` (OC1–OC8). "Conditional" means the computation is sound only if the
named lemma holds. Run each command in the result's folder.

| # | Result | Label | Reproduce (check) |
|---|---|---|---|
| OC1 | Lemma A (product measure): V < 1 ⇒ no covering of ℤ/L | [own argument, unreviewed]; known (Öztürk 2026; Hackmon 2026) | `lp/`: `python lemma_check.py` (brute-force test, 3 min) |
| OC2 | No odd distinct covering with lcm ≤ 11,486,474 | [numerical: certificate checked by an independent script], conditional on OC1; known | `lp/`: `python gen_certs.py 1.2e7 && mv certs_1.2e7.json bulk/ && python verify.py bulk/certs_1.2e7.json` |
| OC3 | Lemma P; excludes every odd L ≤ 10⁶ except 675675 | [own argument, unreviewed] + [numerical: certificate checked by an independent script] | `fiber/`: `python product.py 1000000 && python check.py bulk/pchain_1000000.csv bulk/pcerts_1000000.csv 1000000` |
| OC4 | Odd ⇒ 7 \| Q or 3³·5²·11·13 \| Q | [numerical: certificate checked by an independent script], with [own argument, unreviewed] adaptations of DLLY | `distortion/`: `python verify.py families/<name>.json` (see `distortion/SUMMARY.md`) |
| OC5 | Lemma B′ (tree/cond adaptive measure) + profile reduction | [Lean] (`OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`), 2026-12-03; before that [own argument, reviewed 2026-12-01] (two reviewers) | `floor/SUMMARY.md` (statement); falsification tests in `review6/`, `review7a/`, `review7b/` |
| OC6 | **No odd distinct covering with lcm ≤ 121,750,145,141,624** | [Lean] (`OddCoveringOC6.no_odd_distinct_covering`), 2026-12-04, with all 6,524 listed certificates checked in Lean (`OddCoveringCertsAll.certs_all`). Before that: [numerical: certificate checked by an independent script] for the certificates; the implication "every abundant profile (all e_i ≥ 1) with N_e ≤ X passes ⇒ no odd distinct covering with lcm ≤ X" is [Lean] (`OddCoveringFloor.no_odd_covering`), 2026-12-03. One of the 27,887 certificates is [Lean]: the worst, profile (5,4,2,2,1,1,1,1) with V = 66019241791/66284064000 (`OddCoveringCerts.certified_worst`, kernel evaluation of a computable V proved equal to the real one, `OddCoveringCerts.Vsum_eq_VsumQ`), 2026-12-03; all the others since 2026-12-04 (#293). | `floor/`: `python check.py certs_all_floor.json.xz 121750145141624 all` (12 min); regenerate with `python -u search.py 1e15 all` then `cut.py` |
| OC7 | Odd ⇒ 27 \| Q or 25 \| Q or ω(Q) ≥ 31 | [numerical: certificate checked by an independent script], conditional on DLLY and [own argument, unreviewed] A3-DP, A4-DP | `f1support/`: `python check_f1.py certs/F1_k30_3to127.json certs/no5_K30.json` |
| OC8 | B′ on finite supports: ω ≥ 7; 27 ∤ Q ⇒ ω ≥ 12; 25 ∤ Q ⇒ ω ≥ 11 | [numerical: certificate checked by an independent script], conditional on OC5 and an [own argument, unreviewed] support step | `support/`: `python check.py certs/*.json` |

Negative results (a method that cannot go further) are in `block/`, `adaptive/`, `core/`,
`minmod/`, `caps/`, `joint/`, `fourier/`, `caps2/` and `ledger/`; each SUMMARY says why.

## Folders (in the order they were made)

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
- `floor/`: Lemma B′ (tree/cond adaptive measure) plus a profile reduction: conditional on Lemma B′ and the density step (both [Lean]: `OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`, `OddCoveringDensity.covering_sigma`), no odd covering with lcm ≤ 121,750,145,141,624 (27,887 profile certificates, independent checker). See `floor/SUMMARY.md`.
- `review6/`: the pass-6 reviewer's exact falsification tests for Lemma B′.
- `f1support/`: odd ⇒ 27 | Q or 25 | Q or ω(Q) ≥ 31 (density DP with caps; unreviewed A4-DP). See `f1support/SUMMARY.md`.
- `caps2/`: stronger cap optimisers (annealing, near-exhaustive, permuted stage order) on the 33 floor failures up to 10¹⁵: none clears; the floor is a limit of B′, not of the optimiser. See `caps2/SUMMARY.md`.
- `support/`: B′ with unbounded exponents on finite prime supports (exact tails): ω ≥ 7; 27 ∤ Q ⇒ ω ≥ 12; 25 ∤ Q ⇒ ω ≥ 11; F1 ⇒ ω ≥ 27 (support step unreviewed). See `support/SUMMARY.md`.
- `review7a/`, `review7b/`: the two independent reviewers' falsification scripts for Lemma B′ (pass 7).
- `ledger/`: where the DLLY bound loses on real near-covers (nesting at 3, not loose). See `ledger/SUMMARY.md`.
