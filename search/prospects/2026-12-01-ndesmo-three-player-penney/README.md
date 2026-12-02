# Three-player sequential Penney game

Code for the probe `prospects/2026-12-01-ndesmo-three-player-penney.md`. Python 3 with numpy.

- `spe.py KMAX [KMIN]`: exhaustive backward induction over all triples of words of length k,
  under two tie-breaking rules; prints the equilibrium words and exact win probabilities.
  About 20 s up to k = 8, 2 min for k = 9.
- `path.py KEXACT KCHECK`: exact win probabilities of the conjectured path for k up to KEXACT,
  and player 3's best replies and player 2's best deviation for k up to KCHECK.

```
python spe.py 8
python spe.py 9 9
python path.py 40 10
```
