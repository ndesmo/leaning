"""Abstract Erdos-Szekeres construction of 2^(k-2) points built from the deep-below rule,
as a sanity test for the checker. A point set is a list of x-ranks with a chirotope; we build the
chirotope combinatorially: blocks X (left) and Y (right); if X deep below Y then for p<q in X, r in Y:
chi(p,q,r)=+1, and for p<q in Y, r in X: chi(p,q,r)=-1.
Usage: python es_construction.py k"""
import sys, itertools
from decomp import is_decomposable, check_signotope, max_convex

def combine(X, Y, left_below):
    """X, Y: (n, sig). Y placed to the right of X. left_below: X deep below Y, else Y deep below X."""
    nx, sx = X; ny, sy = Y
    n = nx + ny
    sig = {}
    for a, b, c in itertools.combinations(range(n), 3):
        ina = [t < nx for t in (a, b, c)]
        if all(ina): sig[(a, b, c)] = sx[(a, b, c)]
        elif not any(ina): sig[(a, b, c)] = sy[(a - nx, b - nx, c - nx)]
        elif ina == [True, True, False]:   # p<q in X, r in Y (r rightmost): chi(p,q,r)
            sig[(a, b, c)] = left_below      # +1 iff Y above X-lines
        else:                               # a in X, b<c in Y: chi(b,c,a) = chi(a,b,c)
            sig[(a, b, c)] = left_below      # X below Y-lines: chi(b,c,a)=-1 -> chi(a,b,c)=-1 ... see note
    return n, sig
# note: for a in X, b<c in Y, X deep below Y means chi(b,c,a) = -1; chi(a,b,c) is a cyclic shift of
# (b,c,a), so chi(a,b,c) = -1, i.e. sig False when left_below. Fix below.

def combine2(X, Y, left_below):
    nx, sx = X; ny, sy = Y
    n = nx + ny; sig = {}
    for a, b, c in itertools.combinations(range(n), 3):
        ina = [t < nx for t in (a, b, c)]
        if all(ina): sig[(a, b, c)] = sx[(a, b, c)]
        elif not any(ina): sig[(a, b, c)] = sy[(a - nx, b - nx, c - nx)]
        elif ina == [True, True, False]:
            sig[(a, b, c)] = left_below          # chi(p,q,r)=+1 iff Y above X-lines
        else:
            sig[(a, b, c)] = not left_below      # chi(a,b,c)=chi(b,c,a)=-1 iff X below Y-lines
    return n, sig

ONE = (1, {})

def CC(a, u):
    """no a-cap, no u-cup; C(a+u-4, a-2) points."""
    if a <= 2 or u <= 2: return ONE
    return combine2(CC(a, u - 1), CC(a - 1, u), True)

def ES(k):
    blocks = [CC(k - i, i + 2) for i in range(k - 1)]
    cur = blocks[0]
    for b in blocks[1:]:
        cur = combine2(cur, b, True)    # everything to the left is deep below the new right block
    return cur

if __name__ == '__main__':
    k = int(sys.argv[1])
    n, sig = ES(k)
    print('n', n, 'signotope', check_signotope(sig, n), 'k-gon', max_convex(sig, n, k),
          '(k-1)-gon', max_convex(sig, n, k - 1), 'decomposable', is_decomposable(sig, n))

