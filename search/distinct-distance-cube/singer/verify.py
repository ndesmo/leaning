"""Independent check straight from the definition: read lines 'm n p1 p2 ... pm' (bit strings),
check all strings have length n and all C(m,2) Hamming distances are distinct."""
import sys, itertools
ok = True
for line in open(sys.argv[1]):
    if not line.strip() or line.startswith("#"): continue
    tag, m, n, *pts = line.split()
    m, n = int(m), int(n)
    assert len(pts) == m and all(len(p) == n and set(p) <= {"0", "1"} for p in pts), tag
    ds = [sum(a != b for a, b in zip(x, y)) for x, y in itertools.combinations(pts, 2)]
    good = len(set(ds)) == len(ds)
    ok &= good
    print(tag, m, n, "OK" if good else "FAIL", "maxd", max(ds))
print("ALL OK" if ok else "SOME FAIL")
