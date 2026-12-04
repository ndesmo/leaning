"""Independent reconstruction of all (5,27) covering codes via Kolev's structure (as used by Ostergard-Weakley 2002,
second method): C = {(s,0)} u {(t,1)} u {(u,2)}, s in H, t in phi1(H), u in phi2(H), H the (4,9) Hamming code and
phi1,phi2 ranging over the 72 distinct codes equivalent to H. Canonicalises all 2628 unordered pairs (H fixed) and
prints the classes with |Aut|, private-count profile, multiplicity profile; writes bulk/kolev17.json.
usage: python kolev17.py [procs]"""
import sys, itertools, json, collections
from multiprocessing import Pool
from lib5 import canon, ballarr, holes, private, counts, dig
def hamming4():
    g1, g2 = (1, 0, 1, 1), (0, 1, 1, 2)  # tetracode [4,2,3]_3 (any H works: all equivalent)
    return sorted({sum(((a * g1[i] + b * g2[i]) % 3) * 3 ** i for i in range(4)) for a in range(3) for b in range(3)})
def allH():
    H = hamming4(); out = set()
    for p in itertools.permutations(range(4)):
        for s in itertools.product(list(itertools.permutations(range(3))), repeat=4):
            out.add(tuple(sorted(sum(s[i][dig(h, 4)[p[i]]] * 3 ** i for i in range(4)) for h in H)))
    return sorted(out)
def build(pair):
    A, Bc = pair; H = hamming4()
    C = [h + 81 * 0 for h in H] + [t + 81 for t in A] + [u + 162 for u in Bc]
    return canon(C, 5)
if __name__ == '__main__':
    Hs = allH(); print('distinct Hamming codes', len(Hs))
    B4 = ballarr(4); assert all(not holes(list(h), B4) for h in Hs)
    pairs = list(itertools.combinations_with_replacement(Hs, 2)); print('pairs', len(pairs))
    res = Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 8).map(build, pairs, chunksize=20)
    cls = collections.Counter(c for c, a in res); aut = dict(res)
    B = ballarr(5); out = []
    for c in sorted(cls, key=lambda c: -aut[c]):
        C = list(c); assert not holes(C, B)
        pr = private(C, B)
        row = dict(aut=aut[c], minpriv=min(pr.values()), privhist=sorted(collections.Counter(pr.values()).items()),
                   mult=sorted(collections.Counter(int(v) for v in counts(C, B)).items()), code=C)
        out.append(row); print({k: v for k, v in row.items() if k != 'code'})
    print('classes', len(cls))
    json.dump(out, open('bulk/kolev17.json', 'w'))
