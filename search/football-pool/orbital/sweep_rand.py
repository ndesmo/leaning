"""Random translation subgroups L of dim k in F_3^n, deduped by (weight distr of L, dual weight distr, coord profile)."""
import sys, json, random, itertools
from orbital import solve
from sweep_trans import span

def inv(S, n):
    wd = [0]*(n+1)
    for s in S: wd[sum(1 for x in s if x)] += 1
    prof = tuple(sorted(sum(1 for s in S if s[i]) for i in range(n)))
    # dual weight distribution
    Sl = list(S)
    dd = [0]*(n+1)
    for v in itertools.product(range(3), repeat=n):
        if all(sum(a*b for a, b in zip(v, s)) % 3 == 0 for s in Sl[:]):
            dd[sum(1 for x in v if x)] += 1
    return (tuple(wd), tuple(dd), prof)

n, k, tries, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
W = int(sys.argv[5]) if len(sys.argv) > 5 else 8
random.seed(1)
seen = {}
# always include coordinate subspace
cands = [[tuple(1 if j == n-1-i else 0 for j in range(n)) for i in range(k)]]
for _ in range(tries):
    cands.append([tuple(random.randrange(3) for _ in range(n)) for _ in range(k)])
out = open(f"bulk/rand_n{n}_k{k}.jsonl", "a")
for comb in cands:
    S = span(comb, n)
    if len(S) != 3**k: continue
    I = inv(S, n)
    if I in seen: continue
    seen[I] = comb
    spec = ";".join("T:" + ",".join(map(str, g)) for g in comb)
    r = solve(n, spec, tl, W); r.pop('z', None); r['inv'] = I
    print(json.dumps(r)[:160], flush=True); out.write(json.dumps(r) + "\n"); out.flush()
