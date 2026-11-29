import sys
rows = [l.strip() for l in open(sys.argv[1]) if l.strip()]
n = len(rows[0]); assert all(len(r) == n and set(r) <= {"0", "1"} for r in rows)
D = []
for a in range(len(rows)):
    for b in range(a + 1, len(rows)):
        D.append(sum(1 for k in range(n) if rows[a][k] != rows[b][k]))
print("m =", len(rows), "n =", n, "distinct:", len(set(D)) == len(D), "distances:", sorted(D))
