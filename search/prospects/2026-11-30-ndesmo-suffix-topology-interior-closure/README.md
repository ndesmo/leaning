# Reproduction

Python 3, standard library only. Run from this folder.

```
python kur.py 3 3 direct    # exhaustive, n=3 states, 3 letters; checks the lemma against the definitions
python kur.py 4 2 fast      # exhaustive, n=4, binary (a few minutes)
python search.py 6 3 600 1  # random search, any minimal rank
python search_blocks.py 3 2 3 4000 1   # letters permute 2 blocks of 3 states: finds sc(icL) = 74 at n = 6
python search_blocks.py 4 2 3 3000 1   # finds sc(icL) = 585 at n = 8 (slow)
python verify.py            # the two witnesses, from the definitions only
```

`kur.py`: `direct` builds c(L) = suff(L) by the subset construction and composes with complement;
`fast_ic` and `fast_cic` use the minimal-image lemma of the probe report.
