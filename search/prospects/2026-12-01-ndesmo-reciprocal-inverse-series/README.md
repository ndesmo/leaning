# Reproduction: reciprocal-inverse series

Python 3, standard library only.

```
python tree.py 30        # floating point: unimodular complex prefixes, depth 30
python mu12.py 12 70     # exact: prefixes valued in the 12th roots of unity (about 100 s)
python mu12.py 24 26     # exact: the same for 24th roots of unity
python survive.py 48     # how many prefixes of each length extend to depth 48
python onerel.py 3 11    # triage of another candidate (one-relator monoid growth)
```
