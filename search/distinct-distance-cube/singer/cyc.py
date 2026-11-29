"""Cycle construction: Sidon set A mod even M  ->  m=|A| points in {0,1}^(M/2), all distances distinct.
Bose-Chowla (q prime power, odd q -> even M=q^2-1), Ruzsa (p prime, M=p(p-1)), plus exhaustive min even M.
"""
import sys, itertools
from math import comb

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))

# ---------- finite fields GF(p^k) via polynomial arithmetic ----------
def gf(q):
    for p in range(2, q + 1):
        if is_prime(p):
            k, t = 0, 1
            while t < q: t *= p; k += 1
            if t == q: break
    return p, k

def poly_mulmod(a, b, mod, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    d = len(mod) - 1
    for i in range(len(r) - 1, d - 1, -1):
        c = r[i]
        if c:
            for j in range(d + 1):
                r[i - d + j] = (r[i - d + j] - c * mod[j]) % p
    r = r[:d] + [0] * max(0, d - len(r))
    return r[:d]

def find_primitive_quadratic_ext(q):
    """GF(q^2) as GF(p)[x]/(f), deg f = 2k; return (p, k2, f, generator g)."""
    p, k = gf(q)
    K = 2 * k
    order = q * q - 1
    fac = [r for r in range(2, order + 1) if order % r == 0 and is_prime(r)]
    for coeffs in itertools.product(range(p), repeat=K):
        f = list(coeffs) + [1]
        if f[0] == 0: continue
        g = [0, 1] + [0] * (K - 2)
        def pw(e):
            r = [1] + [0] * (K - 1); b = g[:]
            while e:
                if e & 1: r = poly_mulmod(r, b, f, p)
                b = poly_mulmod(b, b, f, p); e >>= 1
            return r
        one = [1] + [0] * (K - 1)
        if pw(order) != one: continue
        if all(pw(order // r) != one for r in fac):
            return p, k, K, f, g, pw
    raise RuntimeError

def bose(q):
    """Bose: {a : g^a - g in GF(q)} mod q^2-1, i.e. g^a in g + GF(q).  q elements."""
    p, k, K, f, g, pw = find_primitive_quadratic_ext(q)
    order = q * q - 1
    # subfield GF(q) = {0} U {g^{(q+1)j}}
    sub = {tuple([0] * K)}
    for j in range(q - 1):
        sub.add(tuple(pw((q + 1) * j)))
    A = []
    cur = [1] + [0] * (K - 1)
    for a in range(order):
        diff = tuple((cur[i] - g[i]) % p for i in range(K))
        if diff in sub: A.append(a)
        cur = poly_mulmod(cur, g, f, p)
    return sorted(A), order

def ruzsa(p):
    """Ruzsa: {p*i + (p-1)*g^i mod p(p-1) : i=1..p-1}, g primitive root mod p."""
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in range(2, p) if (p - 1) % r == 0 and is_prime(r))) if p > 2 else 1
    M = p * (p - 1)
    return sorted((p * i + (p - 1) * pow(g, i, p)) % M for i in range(1, p)), M

def is_sidon_mod(A, M):
    ds = [(a - b) % M for a in A for b in A if a != b]
    return len(set(ds)) == len(ds)

def to_points(A, M):
    """C_M -> Q_{M/2}: bit k of x is [ (x-k) mod M < M/2 ], k = 0..M/2-1."""
    h = M // 2
    return ["".join("1" if (x - k) % M < h else "0" for k in range(h)) for x in A]

def L(m):
    return min(max(2 * a * (m - a) - 1, 2 * (comb(a, 2) + comb(m - a, 2))) for a in range(0, m + 1))

if __name__ == "__main__":
    for q in [3, 5, 7, 9, 11, 13, 17, 19, 23, 25, 27, 29, 31]:
        A, M = bose(q)
        print("bose", q, len(A), M, is_sidon_mod(A, M), A)
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        A, M = ruzsa(p)
        print("ruzsa", p, len(A), M, is_sidon_mod(A, M), A)
