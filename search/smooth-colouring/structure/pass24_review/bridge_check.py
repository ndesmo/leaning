"""Referee check (pass 24) of the bridge BR in MIXED_15.md section 3.1, on small analogues.

Setting (analogue of n = 195): T = T_n (exponent vectors of 1..n over the primes <= n), pi = primes
dividing n. G0 = G_pi x G_pi' given by cyclic factors; G_pi cyclic, G_pi' NON-cyclic (e.g. Z7^2), so
G0 itself is not cyclic and pass20 Theorem D as literally stated ("G cyclic, G = Z^k/Lambda") does
not apply to G0. For random homomorphisms psi0: Z^k -> G0 we
  1. decide independently, by exact cover on G0, whether psi0(T) tiles G0 (gets B0);
  2. apply step A: k0 = 1 mod exp(G_pi), 0 mod exp(G_pi'), psi = k0*psi0, and check
     psi onto G_pi, injective on T, B = B0 restricted to the coset G_pi (+0) has |G_pi|/|T|
     elements and psi(T) (+) B = G_pi;  (so L' = psi^-1(B) is a tiling with lattice ker psi,
     Z^k/ker psi = G_pi, cyclic);
  3. on the reduced cyclic tiling, check the conclusion of Theorem D: (J_alpha) holds for the
     alpha read off from (T1), with alpha_p <= v_p(|G_pi|) and alpha_p = 1 when p does not divide m.
Controls: psi0 whose pi-part does not tile G_pi must give no tiling of G0 (exact cover on G0
finishes with NONE or hits the node limit, reported separately).

Only psi0 ONTO G0 are used (in step A, phi is the quotient map Z^k -> Z^k/Lambda, so onto); an
earlier version without this filter reported onto_fail > 0, which was that artefact.
Usage: python bridge_check.py n SAMPLES SEED pimods pipmods [maxnodes [ncontrols]]
  e.g. python bridge_check.py 30 400 1 180 7,7
"""
import cmath, itertools, random, sys
from math import gcd

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def tvecs(n):
    ps = primes_upto(n)
    out = []
    for x in range(1, n + 1):
        v = []
        for p in ps:
            e = 0
            while x % p == 0:
                x //= p; e += 1
            v.append(e)
        out.append(v)
    return ps, out

def factor(N):
    f, p = {}, 2
    while N > 1:
        while N % p == 0:
            f[p] = f.get(p, 0) + 1; N //= p
        p += 1
    return f

def lcm(a, b): return a * b // gcd(a, b)

def is_cyclic(mods):
    for p in set(q for m in mods for q in factor(m)):
        if sum(1 for m in mods if m % p == 0) > 1:
            return False
    return True

class Grp:
    def __init__(self, mods):
        self.mods = mods
        self.N = 1
        for m in mods: self.N *= m
    def enc(self, x):
        i = 0
        for a, m in zip(x, self.mods): i = i * m + a % m
        return i
    def add(self, x, y): return tuple((a + b) % m for a, b, m in zip(x, y, self.mods))
    def neg(self, x): return tuple((-a) % m for a, m in zip(x, self.mods))
    def mul(self, t, x): return tuple((t * a) % m for a, m in zip(x, self.mods))
    def els(self): return itertools.product(*[range(m) for m in self.mods])

def image(G, gens, vecs):
    out = []
    for v in vecs:
        x = tuple(0 for _ in G.mods)
        for c, g in zip(v, gens):
            x = G.add(x, G.mul(c, g))
        out.append(x)
    return out

def tile_search(G, A, maxnodes):
    """Exact cover of G by translates x + A. Returns (status, B) with status SAT/NONE/LIMIT."""
    N = G.N
    full = (1 << N) - 1
    els = list(G.els())
    code = {e: G.enc(e) for e in els}
    trans = {}
    for x in els:
        m = 0
        for a in A: m |= 1 << code[G.add(x, a)]
        trans[x] = m
    dec = {v: k for k, v in code.items()}
    negA = [G.neg(a) for a in A]
    nodes = [0]
    sol = []
    def rec(cov):
        if cov == full: return True
        nodes[0] += 1
        if nodes[0] > maxnodes: raise TimeoutError
        low = (~cov) & (cov + 1)
        g = dec[low.bit_length() - 1]
        for na in negA:
            x = G.add(g, na)
            t = trans[x]
            if t & cov == 0:
                sol.append(x)
                if rec(cov | t): return True
                sol.pop()
        return False
    sys.setrecursionlimit(100000)
    try:
        ok = rec(0)
    except TimeoutError:
        return "LIMIT", None
    return ("SAT", list(sol)) if ok else ("NONE", None)

def is_factorisation(G, A, B):
    seen = set()
    for a in A:
        for b in B:
            s = G.add(a, b)
            if s in seen: return False
            seen.add(s)
    return len(seen) == G.N

def subgroup_size(G, gens):
    S = {tuple(0 for _ in G.mods)}
    frontier = list(S)
    while frontier:
        nf = []
        for x in frontier:
            for g in gens:
                y = G.add(x, g)
                if y not in S: S.add(y); nf.append(y)
        frontier = nf
    return len(S)

def crt_to_cyclic(x, mods):
    """Element of prod Z_mods (pairwise coprime) -> Z_N."""
    N = 1
    for m in mods: N *= m
    r = 0
    for a, m in zip(x, mods):
        Mi = N // m
        r += a * Mi * pow(Mi, -1, m)
    return r % N

def jalpha_levels(Acyc, N, pis):
    """Return (alpha from T1, dict alpha -> bool (J_alpha) for all alpha <= v_p(N))."""
    fac = factor(N)
    def F(j):  # transform at character x -> exp(2 pi i j x / N)
        return sum(cmath.exp(2j * cmath.pi * j * a / N) for a in Acyc)
    def vanish_at_order(s):
        return abs(F(N // s)) < 1e-7
    a1 = {}
    for p in pis:
        lv = [k for k in range(1, fac[p] + 1) if vanish_at_order(p ** k)]
        a1[p] = lv
    res = {}
    for alpha in itertools.product(*[range(1, fac[p] + 1) for p in pis]):
        ok = True
        for r in range(1, len(pis) + 1):
            for P in itertools.combinations(range(len(pis)), r):
                s = 1
                for i in P: s *= pis[i] ** alpha[i]
                if not vanish_at_order(s): ok = False
        res[alpha] = ok
    return a1, res

def main():
    n, samples, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    pimods = [int(x) for x in sys.argv[4].split(",")]
    pipmods = [int(x) for x in sys.argv[5].split(",")]
    maxnodes = int(sys.argv[6]) if len(sys.argv) > 6 else 200000
    nctrl = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    rnd = random.Random(seed)
    ps, T = tvecs(n)
    pis = sorted(factor(n))
    Gpi, G0 = Grp(pimods), Grp(pimods + pipmods)
    assert all(set(factor(m)) <= set(pis) for m in pimods)
    assert all(not (set(factor(m)) & set(pis)) for m in pipmods)
    Npi = Gpi.N
    m_pi = Npi // n
    print(f"n={n} pi={pis} G_pi={pimods} (cyclic={is_cyclic(pimods)}) G_pi'={pipmods} "
          f"G0 cyclic={is_cyclic(pimods + pipmods)} |G0|={G0.N} m_pi={m_pi}")
    epi = 1
    for m in pimods: epi = lcm(epi, m)
    epp = 1
    for m in pipmods: epp = lcm(epp, m)
    k0 = next(k for k in range(epi * epp) if k % epi == 1 and k % epp == 0)
    st = dict(tried=0, inj=0, pi_tiles=0, G0_SAT=0, G0_NONE=0, G0_LIMIT=0, stepA_ok=0, stepA_fail=0,
              onto_fail=0, J_ok=0, J_fail=0, ctrl_tests=0, ctrl_fail=0, ctrl_limit=0)
    alphas_seen = {}
    want_pos, want_neg = samples, nctrl
    while st["G0_SAT"] < want_pos or st["ctrl_tests"] + st["ctrl_limit"] < want_neg:
        st["tried"] += 1
        if st["tried"] > 200 * samples * 50: break
        gpi = [tuple(rnd.randrange(m) for m in pimods) for _ in ps]
        Api = image(Gpi, gpi, T)
        if len(set(Api)) != n: continue
        st["inj"] += 1
        stat_pi, _ = tile_search(Gpi, Api, 10 ** 6)
        pi_tiles = stat_pi == "SAT"
        if pi_tiles: st["pi_tiles"] += 1
        if pi_tiles and st["G0_SAT"] >= want_pos: continue
        if not pi_tiles and st["ctrl_tests"] + st["ctrl_limit"] >= want_neg: continue
        gpp = [tuple(rnd.randrange(m) for m in pipmods) for _ in ps]
        g0 = [a + b for a, b in zip(gpi, gpp)]
        if subgroup_size(G0, g0) != G0.N:   # step A has phi = quotient map Z^k -> Z^k/Lambda: onto
            st["not_onto_G0_skipped"] = st.get("not_onto_G0_skipped", 0) + 1
            continue
        A0 = image(G0, g0, T)
        stat, B0 = tile_search(G0, A0, maxnodes)
        if not pi_tiles:
            if stat == "LIMIT": st["ctrl_limit"] += 1
            else:
                st["ctrl_tests"] += 1
                if stat == "SAT": st["ctrl_fail"] += 1   # would contradict Lemma A
            continue
        st["G0_" + stat] += 1
        if stat != "SAT": continue
        assert is_factorisation(G0, A0, B0)
        # step A
        g = [G0.mul(k0, x) for x in g0]
        A = image(G0, g, T)
        npi = len(pimods)
        in_pi = all(all(c == 0 for c in x[npi:]) for x in A + g)
        onto = subgroup_size(G0, g) == Npi
        if not onto: st["onto_fail"] += 1
        B = [b for b in B0 if all(c == 0 for c in b[npi:])]
        Ar = [x[:npi] for x in A]; Br = [x[:npi] for x in B]
        ok = in_pi and onto and len(set(Ar)) == n and len(Br) == m_pi and is_factorisation(Gpi, Ar, Br)
        st["stepA_ok" if ok else "stepA_fail"] += 1
        if not ok or not is_cyclic(pimods): continue
        Acyc = [crt_to_cyclic(x, pimods) for x in Ar]
        a1, res = jalpha_levels(Acyc, Npi, pis)
        fac = factor(Npi)
        alpha = tuple(a1[p][0] if len(a1[p]) == 1 else None for p in pis)
        good = (None not in alpha and res[alpha]
                and all(alpha[i] == 1 for i, p in enumerate(pis) if m_pi % p)
                and all(alpha[i] <= fac[p] for i, p in enumerate(pis)))
        st["J_ok" if good else "J_fail"] += 1
        alphas_seen[alpha] = alphas_seen.get(alpha, 0) + 1
    print(" ".join(f"{k}={v}" for k, v in st.items()))
    print("alpha (from T1) of reduced cyclic tilings:", dict(sorted(alphas_seen.items(), key=str)))

if __name__ == "__main__":
    main()
