"""Sequences of unit complex numbers a_0 = 1, a_1, ... with
(sum a_n t^n)^(-1) = sum a_n^(-1) t^n, i.e. sum_{i+j=n} a_i conj(a_j) = 0 for n >= 1.
Level n: 2 Re a_n = c_n := -sum_{i=1}^{n-1} a_i conj(a_{n-i}) (real). Unimodular iff |c_n| <= 2.
Counts unimodular prefixes by exhaustive search in floating point (tolerance 1e-9),
and reports whether each surviving prefix lies in the roots of unity of order 12.
Usage: python tree.py [depth]"""
import sys, cmath, math
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
TOL = 1e-9
def children(a):
    n = len(a)
    c = -sum(a[i] * a[n - i].conjugate() for i in range(1, n)).real
    if abs(c) > 2 + TOL:
        return []
    x = max(-1.0, min(1.0, c / 2)); y = math.sqrt(max(0.0, 1 - x * x))
    return [complex(x, y)] if y < 1e-7 else [complex(x, y), complex(x, -y)]
level = [[1 + 0j]]
for n in range(1, N + 1):
    nxt = [a + [z] for a in level for z in children(a)]
    dead = sum(1 for a in level if not children(a))
    def in12(a): return all(abs((z ** 12) - 1) < 1e-6 for z in a)
    print(n, "prefixes", len(nxt), "dead parents", dead, "all in mu_12:", sum(map(in12, nxt)))
    level = nxt
    if not level: break
for a in level[:16]:
    print([round(math.degrees(cmath.phase(z))) % 360 for z in a])
