"""gamma_2 (Schur multiplier norm) of arithmetic 0/1 matrices, by semidefinite programming.

gamma_2(A) = min t  s.t.  [[P, A], [A^T, Q]] >= 0,  diag(P) <= t, diag(Q) <= t.
Needs: numpy, cvxpy (with Clarabel or SCS).  Run:  python gamma2.py 16 32 64 100 150 200
Floating point only: every value is [numerical], solver tolerance about 1e-6.
"""
import sys
from math import gcd, log
import numpy as np
import cvxpy as cp


def gamma2(A):
    m, n = A.shape
    Z = cp.Variable((m + n, m + n), PSD=True)
    t = cp.Variable()
    cons = [Z[:m, m:] == A, cp.diag(Z) <= t]
    prob = cp.Problem(cp.Minimize(t), cons)
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def squarefree(k):
    d = 2
    while d * d <= k:
        if k % (d * d) == 0:
            return False
        d += 1
    return True


def coprime_matrix(n):
    # rows with equal radical coincide, and repeating rows/columns leaves gamma_2 unchanged,
    # so it is enough to index by squarefree numbers
    idx = [k for k in range(1, n + 1) if squarefree(k)]
    return np.array([[1.0 if gcd(i, j) == 1 else 0.0 for j in idx] for i in idx])


def divides_matrix(n):
    return np.array([[1.0 if j % i == 0 else 0.0 for j in range(1, n + 1)] for i in range(1, n + 1)])


def tri(k):
    return np.triu(np.ones((k, k)))


if __name__ == "__main__":
    kind = "coprime"
    args = sys.argv[1:]
    if args and not args[0].isdigit():
        kind, args = args[0], args[1:]
    for n in map(int, args):
        A = {"coprime": coprime_matrix, "divides": divides_matrix, "tri": tri}[kind](n)
        g = gamma2(A)
        print(f"{kind} n={n} size={A.shape[0]} gamma2={g:.6f} log n={log(n):.4f} "
              f"loglog n={log(log(n)) if n > 2 else 0:.4f}", flush=True)
