"""Sweep translation subgroups L (subspaces of F_3^n) up to an invariant; orbit IP = quotient covering."""
import sys, json, itertools
from orbital import solve

def span(gens, n):
    S = {tuple([0]*n)}
    for g in gens:
        S = {tuple((a + c*b) % 3 for a, b in zip(s, g)) for s in S for c in range(3)}
    return S

def invariant(S, n):
    wd = [0]*(n+1)
    for s in S: wd[sum(1 for x in s if x)] += 1
    # dual
    D = [v for v in itertools.product(range(3), repeat=n) if all(sum(a*b for a, b in zip(v, s)) % 3 == 0 for s in S)]
    dd = [0]*(n+1)
    for s in D: dd[sum(1 for x in s if x)] += 1
    # coordinate support profile
    prof = tuple(sorted(sum(1 for s in S if s[i]) for i in range(n)))
    return (tuple(wd), tuple(dd), prof)

def classes(n, k):
    seen = {}
    vecs = [v for v in itertools.product(range(3), repeat=n) if any(v)]
    # normalise: first nonzero = 1
    vecs = [v for v in vecs if v[next(i for i, x in enumerate(v) if x)] == 1]
    subs = set()
    for comb in itertools.combinations(vecs, k):
        S = frozenset(span(comb, n))
        if len(S) != 3**k: continue
        if S in subs: continue
        subs.add(S)
        inv = invariant(S, n)
        if inv not in seen:
            seen[inv] = comb
        if k >= 3 and len(subs) > 4000: break
    return seen

if __name__ == '__main__':
    n = int(sys.argv[1]); k = int(sys.argv[2]); tl = float(sys.argv[3])
    out = open(f"bulk/trans_n{n}_k{k}.jsonl", "w")
    cl = classes(n, k)
    print(len(cl), "classes", flush=True)
    for inv, comb in cl.items():
        spec = ";".join("T:" + ",".join(map(str, g)) for g in comb)
        r = solve(n, spec, tl); r.pop('z', None); r['inv'] = inv
        print(json.dumps(r), flush=True); out.write(json.dumps(r) + "\n"); out.flush()
