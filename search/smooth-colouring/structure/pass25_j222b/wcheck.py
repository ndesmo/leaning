"""wcheck.py WITNESS -- pass-25 witness checker for (J_alpha), written from the definition.

Witness format (as in pass24): line 1 "n p ea q eb r ec", line 2 "l=x,y,z ..." for every prime l <= n.
Checks:
  (H) every prime <= n has a value in G = Z_{p^ea} x Z_{q^eb} x Z_{r^ec}; psi(m) is computed by
      factoring m, so psi is a homomorphism by construction;
  (T) the n translates psi(m) + Q, Q = [0,p^(ea-1)) x [0,q^(eb-1)) x [0,r^(ec-1)), cover every cell of
      G exactly once (cell-count array);
  (D) the Fourier definition: A^(chi) = 0 for every chi != 1 whose components have order 1 or p^ea etc.
Exit code 0 iff all checks pass.
"""
import sys, cmath, itertools

def factor(m):
    f, d = {}, 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f

def main():
    L = open(sys.argv[1]).read().split('\n')
    n, p, ea, q, eb, r, ec = map(int, L[0].split())
    N = [p ** ea, q ** eb, r ** ec]; W = [N[0] // p, N[1] // q, N[2] // r]
    psi = {}
    for tok in L[1].split():
        l, v = tok.split('='); psi[int(l)] = tuple(int(x) % N[i] for i, x in enumerate(v.split(',')))
    primes = [l for l in range(2, n + 1) if all(l % d for d in range(2, int(l ** .5) + 1))]
    ok = all(l in psi for l in primes)
    print("H: all primes <= n present:", ok)
    A = []
    for m in range(1, n + 1):
        v = [0, 0, 0]
        for l, e in factor(m).items():
            for i in range(3): v[i] = (v[i] + e * psi[l][i]) % N[i]
        A.append(tuple(v))
    cnt = {}
    for a in A:
        for d in itertools.product(range(W[0]), range(W[1]), range(W[2])):
            c = tuple((a[i] + d[i]) % N[i] for i in range(3)); cnt[c] = cnt.get(c, 0) + 1
    G = N[0] * N[1] * N[2]
    tok = len(cnt) == G and all(v == 1 for v in cnt.values())
    print("T: translates tile G exactly:", tok, "(cells covered %d of %d, max multiplicity %d)" % (len(cnt), G, max(cnt.values())))
    # D: characters k with each k_i = 0 or a unit mod N_i (order exactly N_i) -- if N_i = p_i (ea = 1), order p_i
    def allowed(i):
        if N[i] == 1: return [0]
        pr = [p, q, r][i]
        return [0] + [k for k in range(1, N[i]) if k % pr != 0]
    worst, nch = 0.0, 0
    for k in itertools.product(allowed(0), allowed(1), allowed(2)):
        if k == (0, 0, 0): continue
        s = sum(cmath.exp(2j * cmath.pi * sum(k[i] * a[i] / N[i] for i in range(3))) for a in A)
        worst = max(worst, abs(s)); nch += 1
    dok = worst < 1e-8
    print("D: max |A^(chi)| over %d allowed characters = %.3g -> %s" % (nch, worst, dok))
    allok = ok and tok and dok
    print("PASS" if allok else "FAIL")
    sys.exit(0 if allok else 1)

main()
