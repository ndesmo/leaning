"""Independent covering checker (no shared code): python check.py FILE SIZE. Builds the union of radius-1 balls by
enumerating all single-coordinate changes of each codeword as strings and compares with all 3^6 strings."""
import sys, itertools
C=[l.strip() for l in open(sys.argv[1]) if l.strip()]
assert len(C)==len(set(C))==int(sys.argv[2]) and all(len(c)==6 and set(c)<=set('012') for c in C)
cov=set(C)|{c[:i]+s+c[i+1:] for c in C for i in range(6) for s in '012'}
missing=set(map(''.join,itertools.product('012',repeat=6)))-cov
print('size',len(C),'uncovered',len(missing)); sys.exit(1 if missing else 0)
