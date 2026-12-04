"""Self-test of lib5.canon: random isometries of SA codes give identical canonical forms and |Aut|;
canonical form is itself a code with the same coverage. usage: python testcanon.py"""
import random, glob
from lib5 import canon, dig, ballarr, holes
N = 5; B = ballarr(N); random.seed(1)
codes = [[int(x) for x in l.split()[1:]] for l in open(sorted(glob.glob('bulk/sa27_*.txt'))[0])][:8]
def apply(C):
    p = random.sample(range(N), N); s = [random.sample(range(3), 3) for _ in range(N)]
    return [sum(s[i][dig(c, N)[p[i]]] * 3 ** i for i in range(N)) for c in C]
bad = 0
for C in codes:
    c0 = canon(C, N)
    for _ in range(5):
        bad += canon(apply(C), N) != c0
    assert not holes(list(c0[0]), B)
print('mismatches', bad, 'of', 5 * len(codes))
