"""Analyse 6-cups of a signotope witness (JSON format of upper/check.py).
Reports: #6-cups, E (last points of 6-cups), F (first points), right roots, tau (min transversal, up to 5),
all 4-point transversals, and which 'structured' 4-deletions work.
usage: python ana.py file.json [file2.json ...]"""
import sys, json, itertools


def load(path):
    d = json.load(open(path)); N = d['N']; bits = d['sig']
    trip = list(itertools.combinations(range(N), 3))
    assert len(bits) == len(trip)
    return d, N, {t: bits[k] == '1' for k, t in enumerate(trip)}


def cups6(N, s):
    out = []

    def ext(c):
        if len(c) == 6:
            out.append(tuple(c)); return
        for x in range(c[-1] + 1, N):
            if len(c) < 2 or s[(c[-2], c[-1], x)]:
                ext(c + [x])
    for a in range(N):
        ext([a])
    return out


def analyse(path, verbose=True):
    d, N, s = load(path)
    C = cups6(N, s)
    E = sorted({I[-1] for I in C}); F = sorted({I[0] for I in C})
    rr = [v for v in range(N) if all(s[(v, x, y)] for x, y in itertools.combinations(range(v + 1, N), 2))]
    sets = [set(I) for I in C]
    tau = None; trans4 = []
    for k in range(0, 6):
        hits = [T for T in itertools.combinations(range(N), k) if all(set(T) & I for I in sets)]
        if hits:
            tau = k
            if k <= 4:
                trans4 = [T for T in itertools.combinations(range(N), 4) if all(set(T) & I for I in sets)]
            break
    res = dict(N=N, ncups=len(C), E=E, F=F, rr=rr, tau=tau, n4=len(trans4))
    if verbose:
        print(path, res)
        if len(E) >= 5:
            for drop in itertools.combinations(range(len(E)), len(E) - 4):
                D = set(E) - {E[i] for i in drop}
                ok = all(D & I for I in sets)
                if ok:
                    print('  E-subset deletion works: keep E positions', [i + 1 for i in drop])
        print('  4-transversals (first 10):', trans4[:10])
    return res, C, E, F, trans4


if __name__ == '__main__':
    for p in sys.argv[1:]:
        analyse(p)
