"""Fresh checker from the definition: python check10.py FILE -> size, #uncovered words of {0,1,2}^6 (radius 1)."""
import sys, itertools
C = {l.strip() for l in open(sys.argv[1]) if l.strip()}
assert all(len(c) == 6 and set(c) <= set('012') for c in C)
def d(x, y): return sum(a != b for a, b in zip(x, y))
U = [x for x in map(''.join, itertools.product('012', repeat=6)) if min(d(x, c) for c in C) > 1]
print(len(C), 'distinct words; uncovered', len(U)); sys.exit(1 if U else 0)
