"""Independent feasibility check (HiGHS) of the orbit IP with sum z <= M, for TRANSLATION groups only,
adding z_{orbit of 0} >= z_O for all O (valid: the translation group F_3^n permutes the cosets of L
transitively and preserves c(O,O') = #{ball offsets e : O' + e = O}).
Matrix built here from the coset/offset definition, not from orbital.py or check.py.
Usage: python check_feas.py n "T:..;T:.." M timelimit"""
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
n = int(sys.argv[1]); gens = [tuple(map(int, g[2:].split(','))) for g in sys.argv[2].split(';')]
M = int(sys.argv[3]); tl = float(sys.argv[4])
L = {tuple([0]*n)}
for g in gens:
    L = {tuple((a + c*b) % 3 for a, b in zip(x, g)) for x in L for c in range(3)}
pts = list(itertools.product(range(3), repeat=n))
rep = {}; cos = []
for x in pts:
    if x in rep: continue
    for l in L: rep[tuple((a+b) % 3 for a, b in zip(x, l))] = len(cos)
    cos.append(x)
k = len(cos); s = len(L)
offs = [tuple([0]*n)] + [tuple(c if j == i else 0 for j in range(n)) for i in range(n) for c in (1, 2)]
C = np.zeros((k, k))
for Op, x in enumerate(cos):
    for e in offs:
        C[rep[tuple((a+b) % 3 for a, b in zip(x, e))], Op] += 1
A = [C, np.ones((1, k))]; lb = [np.full(k, s), [-np.inf]]; ub = [np.full(k, np.inf), [M]]
o0 = rep[tuple([0]*n)]
SB = np.zeros((k, k))
for O in range(k):
    SB[O, o0] += 1; SB[O, O] -= 1
A.append(SB); lb.append(np.zeros(k)); ub.append(np.full(k, np.inf))
res = milp(c=np.zeros(k), constraints=LinearConstraint(np.vstack(A), np.concatenate(lb), np.concatenate(ub)),
           integrality=np.ones(k), bounds=Bounds(0, s), options=dict(time_limit=tl))
print(f"n={n} |L|={s} cosets={k} M={M}: HiGHS status={res.status} {res.message}")
