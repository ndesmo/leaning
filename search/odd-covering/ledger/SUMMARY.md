# Slack ledger on real near-covers (pass 6, 2026-12-01)

Diagnostic: where does the DLLY distortion bound lose against real adversaries? All numbers
[numerical, float, diagnostic].

## Best near-covers found (`sa.py`, `cpsat.py`)
- 45045 (47 moduli, Σ1/d = 1.327): min uncovered 5739/45045 = 0.12741 (all 8 annealing seeds).
  CP-SAT (900 s) found only 5927 and proved no bound.
- 675675 (95 moduli): min uncovered 0.07623 (4 seeds: 0.0762–0.0793).

## Ledger (`ledger.py`; exact split of each stage, matches the bound to 1e-16; δ = 1/4, 1/3, 2/5, 1/2)
| adversary | uncovered | bound | true sum | gap | union | cap | nest (share of gap) |
|---|---|---|---|---|---|---|---|
| best, 45045 | .127 | .355 | .240 | .115 | 0 | .002 | q=3 .079 (69%); 5: 9%; 7: 15%; 11: 5% |
| best, 675675 | .076 | .575 | .427 | .148 | 0 | .003 | q=3 .092 (62%); 5: 21%; 7: 6%; 11: 9% |
| nested extremal, 45045 | .164 | .355 | .328 | .028 | .027 | .001 | 0 |
| nested extremal, 675675 | .145 | .575 | .425 | .150 | .112 | .038 | 0 |

- The hinge loses nothing (equality, DLLY Lemma 2.1(4)); no tail at finite L; union, cap and
  completion are each ≤ 2%.
- The Thm 2.6 nesting step at the 3-coordinate is ≈ 62–69% of the gap on real covers, **but it is
  not loose**: a legal nested configuration (`extremal.py`) covers almost as well and attains 92% of
  the bound on 45045. Any sharpening must use the fact that the classes cover.

## Replacement tested: fibre lemma at the core [own argument, unreviewed]
If the classes cover ℤ/(C·N), each core point x uncovered by the C-classes has its applicable
classes (reduced mod N) covering ℤ/N with multiplicities k_x. Run DLLY on ℤ/N with weights k·p^−e
and require every fibre value ≥ 1 (`fibre_ascent.py`, `fibre_game.py`).
- Core {3} on 45045: 0.355 → 0.303 (ceiling 0.265, ≈ 58% of the possible gain). 765765: 0.388 →
  0.298; 675675: 0.575 → 0.394 (weak search).
- Core {3,5}: 0.112 on 45045, but hopeless for families (fibre multiplicity ~3.5 makes the tail
  cost 0.55–1.72).
- Family ceilings (`family_proxy.py`, D₃ replaced by its mean): 7∤Q 1.276 → ceiling 0.998, ≈ 1.11
  at 58% recovery; F1 1.4215 → 1.222, ≈ 1.31. Neither excluded.

## Reproduce (from this folder)
```
python sa.py 45045 8 6000 bulk/sa_45045.json
python sa.py 675675 4 800 bulk/sa_675675.json
python cpsat.py 45045 900 10
python extremal.py 45045; python extremal.py 675675
python ledger.py bulk/sa_45045.json 0
python fibre_ascent.py 45045 3 4 bulk/sa_45045.json
python fibre_ascent.py 45045 3,5 4 bulk/sa_45045.json bulk/extremal_45045.json
python family_proxy.py ../distortion/families/excl7.json 3
python family_proxy.py ../caps/families/excl_v3le2_v5le1.json 3
```
`maxtrue.py` was stopped without results (too slow).
