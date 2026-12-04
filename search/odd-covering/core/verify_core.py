"""Independent checker (shares no code with core.py/adv.py): for a class file from adv*.py,
rebuild the classes as residues R mod d = 3^i 5^j on Z/L, L = 3^a 5^b (by CRT), enumerate
n in [0, L), and solve from the definitions the LP
    min mu(covered)  s.t.  mu prob. on Z/L,
    mu(n = r mod 3^i) <= g3 / 3^i                                      (all i <= a, r)
    mu(n = r mod 5^j and n = t mod 3^a) <= (g5 / 5^j) mu(n = t mod 3^a)  (all j <= b, r, t)
in exact rationals? -> No: scipy HiGHS (float); we report the LP value and its dual-feasible
bound (HiGHS optimality). usage: python verify_core.py bulk/adv_3_2.json a b"""
import sys, json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def crt(r3, m3, r5, m5):
    for n in range(m3 * m5):
        if n % m3 == r3 % m3 and n % m5 == r5 % m5: return n

def lp(L, a, b, classes, g3, g5):
    covered = [False] * L
    for (i, j), (r3, r5) in classes.items():
        d = 3 ** i * 5 ** j; R = crt(r3, 3 ** i, r5, 5 ** j)
        for n in range(R, L, d): covered[n] = True
    rows, cols, vals, rhs = [], [], [], []
    k = 0
    for i in range(1, a + 1):
        for r in range(3 ** i):
            for n in range(L):
                if n % 3 ** i == r: rows.append(k); cols.append(n); vals.append(1.0)
            rhs.append(g3 / 3 ** i); k += 1
    T = 3 ** a
    for t in range(T):
        fib = [n for n in range(L) if n % T == t]
        for j in range(1, b + 1):
            for r in range(5 ** j):
                c = g5 / 5 ** j
                for n in fib:
                    rows.append(k); cols.append(n); vals.append((1.0 if n % 5 ** j == r else 0.0) - c)
                rhs.append(0.0); k += 1
    A = coo_matrix((vals, (rows, cols)), shape=(k, L)).tocsr()
    res = linprog(np.array(covered, float), A_ub=A, b_ub=rhs, A_eq=np.ones((1, L)), b_eq=[1.0],
                  bounds=(0, None), method='highs')
    assert res.status == 0
    return res.fun, sum(covered) / L

if __name__ == "__main__":
    f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    data = json.load(open(f)); L = 3 ** a * 5 ** b
    worst = 0
    for key, rec in data.items():
        g3, g5 = map(float, key.split(','))
        cls = {tuple(map(int, k.split(','))): tuple(v) for k, v in rec['cls'].items()}
        assert len(cls) == (a + 1) * (b + 1) - 1 and len({k for k in cls}) == len(cls)
        v, unif = lp(L, a, b, cls, g3, g5)
        worst = max(worst, abs(v - rec['V']))
        print(key, 'generator %.6f  checker LP %.6f  uniform-covered %.4f' % (rec['V'], v, unif), flush=True)
    print('max |diff| =', worst)
