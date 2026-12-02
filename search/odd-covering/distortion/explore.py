"""Float exploration of the DLLY/BBMST distortion bound (not rigorous).

Model (DLLY 2611.15110, Thm 2.6 + (4) + (12)):
  coordinates processed in a fixed order; before stage p the comparison variable
  X = prod_{q processed} D_q, D_q = T_q + 1, P(T_q >= e) = gamma_q / q^e,
  gamma_q = c_q = 1/(1-delta_q) for distorted stages, gamma_3 = 2 for the
  conditioned 3-coordinate (Lemma 2.12 / Cor 2.13).
  Stage bound: L_p <= c_p/(p-1) * E (X - delta_p (p-1))_+ .
Excluded primes (q not dividing Q) are simply absent.
"""
import numpy as np, sys, math
from sympy import primerange

H = 4000
DSTAR = 12

def dist_mult(gamma, q, dstar=DSTAR):
    # P(D=1)=1-gamma/q, P(D=d)=gamma(q-1)/q^d (d>=2); tail beyond dstar -> 1 (lower bound Y)
    pi = np.zeros(dstar + 1)
    pi[1] = 1 - gamma / q
    for d in range(2, dstar + 1):
        pi[d] = gamma * (q - 1) / q ** d
    rho = gamma / q ** dstar
    return pi, rho

def update(qv, gamma, q):
    pi, rho = dist_mult(gamma, q)
    new = pi[1] * qv
    for d in range(2, len(pi)):
        m = H // d
        new[d * np.arange(1, m + 1)] += pi[d] * qv[1:m + 1]
    new[1] += rho
    return new

def moments_mult(gamma, q):
    return (1 + gamma / (q - 1), 1 + gamma * (7 * q * q - 2 * q + 1) / (q - 1) ** 3)

U = np.arange(H + 1, dtype=float)

def stage(qv, M1, p, delta):
    c = 1 / (1 - delta)
    a = delta * (p - 1)
    k = int(math.ceil(a))
    s = np.sum((a - U[1:k]) * qv[1:k]) if k > 1 else 0.0
    return c / (p - 1) * (M1 - a + s)

def run(order, gamma0, deltas, pmax_explicit=10**5, verbose=False, delta_default=None):
    """order: list of primes processed by distortion; gamma0: dict prime->gamma for initial
    conditioned coords. deltas: dict p->delta (default delta_default(p))."""
    qv = np.zeros(H + 1); qv[1] = 1.0
    M1 = M3 = 1.0
    for q, g in gamma0.items():
        qv = update(qv, g, q)
        m1, m3 = moments_mult(g, q); M1 *= m1; M3 *= m3
    total = 0.0
    per = []
    for p in order:
        d = deltas.get(p, delta_default(p) if delta_default else 0.5)
        Lp = stage(qv, M1, p, d)
        total += Lp
        per.append((p, d, Lp))
        c = 1 / (1 - d)
        qv = update(qv, c, p)
        m1, m3 = moments_mult(c, p); M1 *= m1; M3 *= m3
    return total, M1, M3, per

def tail_cubic(M3, primes, delta=0.5):
    # sum over primes of c*4*M3/(27 delta^2 (p-1)^3), updating M3
    c = 1 / (1 - delta)
    C = c * 4 / (27 * delta * delta)
    tot = 0.0
    for p in primes:
        tot += C * M3 / (p - 1) ** 3
        M3 *= 1 + c * (7 * p * p - 2 * p + 1) / (p - 1) ** 3
    return tot, M3

if __name__ == "__main__":
    excl = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    P1 = 20000
    order = [p for p in primerange(5, P1) if p != excl]
    best = None
    for dd in [0.25, 0.3, 0.35, 0.4, 0.45, 0.5]:
        t, M1, M3, per = run(order, {3: 2.0}, {}, delta_default=lambda p: dd)
        print(excl, dd, t, M1, M3)
