"""fast separation: max over A of sum_x mu_x g(Y_A(x)), Y_A = sum_d beta_d 1{x=r_d mod d}"""
import numpy as np
from core315 import N, DIV, MASK, X
def Ychain(beta):
    return sum(beta[d] * (X % d == 0) for d in DIV)
def ascent(A, mu, g, beta):
    Y = sum(beta[d] * MASK[d][A[d]] for d in DIV)
    cur = float(mu @ g(Y)); ch = True
    while ch:
        ch = False
        for d in DIV[1:]:
            b = beta[d]
            if b == 0: continue
            Yb = Y - b * MASK[d][A[d]]
            gain = np.bincount(X % d, weights=mu * (g(Yb + b) - g(Yb)), minlength=d)
            base = float(mu @ g(Yb))
            r = int(np.argmax(gain))
            if base + gain[r] > cur + 1e-13:
                A = dict(A); A[d] = r; Y = Yb + b * MASK[d][r]; cur = base + gain[r]; ch = True
    return A, cur
def best_A(mu, g, beta, restarts=3):
    Y0 = Ychain(beta); G0 = g(Y0)
    # v(x0) = sum_x mu[x] G0[(x-x0)%N]
    idx = (X[None, :] - X[:, None]) % N
    v = G0[idx] @ mu
    out = []
    for x0 in np.argsort(-v)[:restarts]:
        out.append(ascent({d: int(x0) % d for d in DIV}, mu, g, beta))
    return max(out, key=lambda z: z[1])
