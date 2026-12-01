"""Check the two witnesses from the definitions (no lemma): prints (sc L, sc cL, sc icL, sc cicL)."""
from kur import direct
W = [(6, ((3, 5, 4, 1, 2, 1), (5, 3, 4, 0, 2, 1), (1, 2, 0, 5, 5, 3)), {1, 2, 4, 5}),
     (8, ((5, 7, 5, 6, 0, 2, 3, 1), (0, 3, 2, 1, 7, 5, 6, 5), (7, 5, 6, 4, 0, 3, 1, 0)), {0, 3, 4, 5, 6})]
for n, delta, F in W:
    print(n, direct(delta, F, n), "2^n-1 =", 2 ** n - 1)
