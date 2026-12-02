"""Float exploration (NOT rigorous): distortion bound for odd coverings whose lcm has prime
support inside S = {3} u {p_2 < ... < p_k}, exponents arbitrary (uncapped T_q).
Stage p: L_p = c_p E( X/(p-1) - delta_p )_+ , X = prod_{q in S, q<p} D_q,
P(T_q >= e) = gamma_q q^-e (all e >= 1), D_q = T_q + 1, gamma_3 = 2, gamma_q = c_q = 1/(1-delta_q).
E(X-a)_+ = E X - a + sum_{u<a} (a-u) P(X=u), with P(X=u) exact for u <= H.
"""
import numpy as np, math, sys

def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]

def law(g, q, H):
    # P(D=d) for d=1..H : P(T=d-1) = P(T>=d-1)-P(T>=d)
    pi = np.zeros(H + 1)
    pi[1] = 1 - g / q
    for d in range(2, H + 1):
        v = g * (q - 1) / float(q) ** d
        if v < 1e-30: break
        pi[d] = v
    return pi

def conv(dist, pi):
    H = len(dist) - 1
    new = pi[1] * dist
    for d in range(2, H + 1):
        if pi[d] == 0: break
        m = H // d
        new[d * np.arange(1, m + 1)] += pi[d] * dist[1:m + 1]
    return new

def ED(g, q):  # E D = 1 + g/(q-1)
    return 1 + g / (q - 1)

def total(S, deltas, H=None, parts=False):
    S = sorted(S); assert S[0] == 3
    if H is None: H = max(S) // 2 + 2
    dist = np.zeros(H + 1); dist[1] = 1.0
    dist = conv(dist, law(2.0, 3, H)); EX = ED(2.0, 3)
    U = np.arange(H + 1, dtype=float)
    tot = 0.0; L = []
    for p, d in zip(S[1:], deltas):
        c = 1 / (1 - d); a = d * (p - 1)
        kk = int(math.ceil(a))
        s = EX - a + np.sum((a - U[1:kk]) * dist[1:kk])
        Lp = c / (p - 1) * s
        tot += Lp; L.append(Lp)
        dist = conv(dist, law(c, p, H)); EX *= ED(c, p)
    return (tot, L) if parts else tot

if __name__ == "__main__":
    PR = [p for p in sieve(5000) if p > 2]
    for d in [0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]:
        tot, L = total(PR[:200], [d] * 199, parts=True)
        cum = np.cumsum(L)
        ks = [k for k in (5, 6, 7, 8, 9, 10, 12, 15, 20, 30, 50, 100, 200) if k - 1 <= len(cum)]
        print(d, " ".join("k%d:%.3f" % (k, cum[k - 2]) for k in ks))
