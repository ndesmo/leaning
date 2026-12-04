"""Re-solve the real AME(8,4) LP with HiGHS and CLARABEL (cvxpy); report residuals on
max-abs-normalised exact integer rows and the max-min slack. Usage: python check_feasible.py [n m]"""
import sys, numpy as np, cvxpy as cp
from real_lp import solve, LP
n, m = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (8, 2)
out, res, L, free = solve(n, m, True)
eq, ub, zero = L.build()
nrm = lambda R: np.array([[float(x) for x in r] for r in R]) / np.array([[max(abs(float(x)) for x in r)] for r in R])
E, U = nrm(eq)[:, free], nrm(ub)[:, free]
x = res.x
print('HiGHS:', out['status'], ' max|eq res|', np.abs(E @ x).max(), ' min ub', (U @ x).min(), ' min x', x.min())
y = cp.Variable(len(free)); t = cp.Variable()
i0 = free.index(L.vidx[(n,) + (0,) * (L.T - 1)])
prob = cp.Problem(cp.Maximize(t), [E @ y == 0, U @ y >= t, y >= t, y[i0] == 1, t <= 1])
prob.solve(solver=cp.CLARABEL)
print('CLARABEL max-min slack (rows+vars):', prob.status, prob.value)
