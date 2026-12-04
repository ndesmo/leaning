"""Anatomy report for length N: python analyze5.py N K [procs]
Reads bulk/ SA files (N=5: sa{K}_*.txt, sa{K-1}_*.txt; N=4: sa9.txt, sa8.txt) and prints:
 - (K-1)-sets: hole-count histogram; for min-hole sets: hole-distance histogram, exact classes, whether
   some single word covers all holes (i.e. the set is a K-code minus a word), least private count;
 - K-codes: exact classes (canonical form under S_3 wr S_N), frequencies, |Aut|, private-count profile,
   cover-multiplicity profile, Chao1. Writes bulk/classes{N}.json."""
import sys, glob, json, collections, itertools
from multiprocessing import Pool
import numpy as np
from lib5 import ballarr, holes, private, counts, dist, canon, groupsize

N, K = int(sys.argv[1]), int(sys.argv[2]); P = int(sys.argv[3]) if len(sys.argv) > 3 else 8
B = ballarr(N)
def files(k): return sorted(set(glob.glob(f'bulk/sa{k}_*.txt') + glob.glob(f'bulk/sa{k}.txt')))
def load(k):
    out = []
    for p in files(k):
        for l in open(p):
            t = l.split()
            if t: out.append((int(t[0]), [int(x) for x in t[1:]]))
    return out
def can(C): return canon(C, N)

def chao1(freq):
    f1 = sum(1 for v in freq if v == 1); f2 = sum(1 for v in freq if v == 2); S = len(freq)
    return S + (f1 * f1 / (2 * f2) if f2 else f1 * (f1 - 1) / 2)

if __name__ == '__main__':
    res = {}
    pool = Pool(P)
    # ---- (K-1)-sets
    S = load(K - 1)
    for h, C in S: assert len(holes(C, B)) == h and len(set(C)) == K - 1
    hh = collections.Counter(h for h, _ in S)
    print(f'[{K-1}-sets] {len(S)} SA end states; hole histogram {sorted(hh.items())}')
    mh = min(hh); M = [C for h, C in S if h == mh]
    dh = collections.Counter(); onecover = 0; minpriv = collections.Counter()
    for C in M:
        H = holes(C, B)
        for a, b in itertools.combinations(H, 2): dh[dist(a, b, N)] += 1
        # some word whose ball contains every hole?
        if any(all(x in set(B[w]) for x in H) for w in range(3 ** N)): onecover += 1
        minpriv[min(private(C, B).values())] += 1
    print(f'  min holes {mh}: {len(M)} sets; pairwise hole distances {sorted(dh.items())}')
    print(f'  sets whose holes lie in one ball (= K-code minus a word): {onecover}/{len(M)}; least private count {sorted(minpriv.items())}')
    cl = pool.map(can, M)
    cc = collections.Counter(c for c, a in cl); aut = {c: a for c, a in cl}
    print(f'  exact classes of min-hole sets: {len(cc)}; sizes {sorted(cc.values(), reverse=True)}; |Aut| {sorted(aut[c] for c in cc)}; Chao1 {chao1(cc.values()):.1f}')
    perclass = []
    for c in cc:
        H = holes(list(c), B)
        perclass.append(dict(n=cc[c], aut=aut[c], hole_dists=sorted(collections.Counter(dist(a, b, N) for a, b in itertools.combinations(H, 2)).items())))
    for p in sorted(perclass, key=lambda p: -p['n']): print('   ', p)
    res['sub'] = dict(hist=sorted(hh.items()), minholes=mh, nmin=len(M), dists=sorted(dh.items()), onecover=onecover,
                      classes=[[list(c), cc[c], aut[c]] for c in cc])
    # ---- K-codes
    Cs = [C for h, C in load(K) if h == 0]
    for C in Cs: assert not holes(C, B) and len(set(C)) == K
    cl = pool.map(can, Cs)
    cc = collections.Counter(c for c, a in cl); aut = {c: a for c, a in cl}
    G = groupsize(N)
    print(f'[{K}-codes] {len(Cs)} SA codes, {len(set(tuple(sorted(C)) for C in Cs))} distinct sets; exact classes {len(cc)}; Chao1 {chao1(cc.values()):.1f}')
    tot = sum(1 / aut[c] for c in cc)
    rows = []
    for c in sorted(cc, key=lambda c: -cc[c]):
        C = list(c); pr = private(C, B); cnt = counts(C, B)
        mult = sorted(collections.Counter(int(v) for v in cnt).items())
        rows.append(dict(n=cc[c], aut=aut[c], orbit=G // aut[c], expected_if_uniform=round(len(Cs) * (1 / aut[c]) / tot, 1),
                         minpriv=min(pr.values()), privhist=sorted(collections.Counter(pr.values()).items()), mult=mult))
        print('   ', rows[-1])
    res['codes'] = dict(n=len(Cs), classes=[[list(c), cc[c], aut[c]] for c in cc], rows=rows)
    json.dump(res, open(f'bulk/classes{N}.json', 'w'))
