"""Standalone verifier. usage: python verify.py n solfile  -> prints size, number of uncovered words, and the holes."""
import sys, itertools
n = int(sys.argv[1]); code = [l.strip() for l in open(sys.argv[2]) if l.strip()]
assert all(len(c) == n and set(c) <= set('012') for c in code) and len(set(code)) == len(code)
unc = [''.join(w) for w in itertools.product('012', repeat=n)
       if all(sum(a != b for a, b in zip(w, c)) > 1 for c in code)]
print(f'size={len(code)} uncovered={len(unc)} holes={unc}')
