# Reproduction

```
python exhaust.py 5            # one n per run, n = 2..5; numpy batches (too memory-hungry for n = 6 here)
python exhaust_lowmem.py 6     # n = 6, all 7,828,354 antichains, about 6.5 minutes, tiny memory
```

Both test `N(A)^2 >= 2^n |A|^2` in exact integers, where
`N(A) = sum_S |sum_{x in A} (-1)^{S.x}|`, and print the minimum of `N(A)` for each size.
Masks: bit `x` of the mask is set when the point `x` of `{0,1}^n` (as a binary number) is in `A`.
