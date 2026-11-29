"""symcheck.py -- control for the Aut(G) symmetry step of rsearch.rs (pass 16).
For every value g of psi(2), run `rsearch --count --alllarge --fix` with only psi(2) = g forced and
check that the count is constant on Aut(G)-orbits (orbit of (a,b,c) = same gcd in each coordinate).
Usage: python symcheck.py n p q r [extra rsearch flags...]"""
import sys, subprocess, math, collections, os
n, p, q, r = map(int, sys.argv[1:5]); extra = sys.argv[5:]
mp, mq = p * p, q * q
cnt = {}
os.makedirs("tmp", exist_ok=True)
for a in range(mp):
    for b in range(mq):
        for c in range(r):
            open("tmp/fix2.txt", "w").write(f"2={a},{b},{c}\n")
            out = subprocess.run(["./rsearch.exe", str(n), str(p), str(q), str(r), "--count", "--alllarge", "--fix", "tmp/fix2.txt"] + extra,
                                 capture_output=True, text=True).stdout.strip().split("\n")[-1]
            cnt[(a, b, c)] = int(out.split()[1])
orb = collections.defaultdict(set)
for (a, b, c), v in cnt.items():
    orb[(math.gcd(a, mp), math.gcd(b, mq), math.gcd(c, r))].add(v)
bad = {k: v for k, v in orb.items() if len(v) > 1}
print(f"SYMCHECK n={n} p={p} q={q} r={r} extra={extra} values={len(cnt)} orbits={len(orb)} total={sum(cnt.values())} nonconstant_orbits={len(bad)}")
for k in sorted(orb): print("  orbit", k, sorted(orb[k]))
