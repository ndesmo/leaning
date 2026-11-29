"""Independent checker for lattice (Z^d, l1) perfect sets written by ddc.exe.

Usage: python verify.py SOLS_FILE [--bits OUT] [--classes] [--m6json PATH]
Each line: BOX (x,..) (x,..) ...  Checks: points in the box, all C(m,2) l1 distances distinct and
equal to 1..n with n = sum of spans; converts each set to bit strings (thermometer code per
coordinate) and re-checks the Hamming distances from the bits.
--classes: canonical cube-isometry class (cut weights up to point relabelling), m <= 8 only.
"""
import itertools
import json
import sys


def parse(line):
    w = line.split()
    box = tuple(int(t) for t in w[0].split("x"))
    pts = [tuple(int(t) for t in p.strip("()").split(",")) for p in w[1:]]
    return box, pts


def bits(box, p):
    return "".join("1" * x + "0" * (a - x) for x, a in zip(p, box))


def check(box, pts):
    n = sum(box)
    m = len(pts)
    assert all(0 <= x <= a for p in pts for x, a in zip(p, box))
    ds = sorted(sum(abs(x - y) for x, y in zip(p, q)) for p, q in itertools.combinations(pts, 2))
    assert n == m * (m - 1) // 2 and ds == list(range(1, n + 1)), (box, pts, ds)
    bs = [bits(box, p) for p in pts]
    hd = sorted(sum(c != e for c, e in zip(u, v)) for u, v in itertools.combinations(bs, 2))
    assert hd == list(range(1, n + 1))
    return bs


def cutclass_from_bits(bs):
    m = len(bs)
    cuts = {}
    for j in range(len(bs[0])):
        S = frozenset(i for i in range(m) if bs[i][j] == "1")
        if 0 in S:
            S = frozenset(range(m)) - S
        if S:
            cuts[S] = cuts.get(S, 0) + 1
    return canon(cuts, m)


def canon(cuts, m):
    best = None
    for perm in itertools.permutations(range(m)):
        items = []
        for S, w in cuts.items():
            T = frozenset(perm[i] for i in S)
            if 0 in T:
                T = frozenset(range(m)) - T
            items.append((tuple(sorted(T)), w))
        items.sort()
        if best is None or items < best:
            best = items
    return tuple(best)


def main():
    a = sys.argv[1:]
    path = a[0]
    out = a[a.index("--bits") + 1] if "--bits" in a else None
    lines = [l for l in open(path) if l.strip()]
    res = []
    classes = set()
    for l in lines:
        box, pts = parse(l)
        bs = check(box, pts)
        res.append((box, pts, bs))
        if "--classes" in a:
            classes.add(cutclass_from_bits(bs))
    print("OK", len(res), "sets verified (distances exactly 1..n, l1 and Hamming)")
    if "--classes" in a:
        print("distinct cube-isometry classes:", len(classes))
    if "--m6json" in a:
        js = json.load(open(a[a.index("--m6json") + 1]))
        allc = set()
        for e in js:
            cuts = {}
            for S, w in e["cuts"]:
                S = frozenset(S)
                if 0 in S:
                    S = frozenset(range(6)) - S
                cuts[S] = cuts.get(S, 0) + w
            allc.add(canon(cuts, 6))
        print("m6 json classes:", len(allc), " lattice classes contained:", len(classes & allc),
              " lattice classes not in json:", len(classes - allc))
    if out:
        with open(out, "w") as f:
            for box, pts, bs in res:
                f.write("box %s points %s\n" % ("x".join(map(str, box)), " ".join(map(str, pts))))
                f.write("bits " + " ".join(bs) + "\n")


if __name__ == "__main__":
    main()
