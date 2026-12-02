"""Exact u(M) by exhaustive branch-and-bound (independent of search/product code).

u(M) = min over (a_d mod d for every divisor d>1 of M) of #{x in Z/M : x not= a_d mod d for all d}.
Exhaustive DFS over divisors in increasing order; residue of the first divisor fixed to 0 (translation
x -> x + c is a bijection of Z/M mapping choices to choices and preserving the uncovered count, and it
acts transitively on residues mod the first divisor). Prune when
   uncovered(current) - sum_{remaining d} (max new points class d could cover) >= best,
where the max is computed exactly for the current covered set (max over residues of newly covered points)
for the next divisor and as M/d for the later ones.
Usage: python brute.py M [M ...]   -> prints  M,u,nodes
"""
import sys

def run(M):
    ds = [d for d in range(2, M + 1) if M % d == 0]
    full = (1 << M) - 1
    cls = {d: [sum(1 << x for x in range(a, M, d)) for a in range(d)] for d in ds}
    tail = [0] * (len(ds) + 1)
    for i in range(len(ds) - 1, -1, -1):
        tail[i] = tail[i + 1] + M // ds[i]
    best = [M + 1]
    nodes = [0]

    def dfs(i, cov):
        nodes[0] += 1
        unc = M - bin(cov).count("1")
        if unc < best[0] and i == len(ds):
            best[0] = unc
            return
        if i == len(ds):
            return
        if unc - tail[i] >= best[0]:
            return
        d = ds[i]
        opts = []
        rng = [0] if i == 0 else range(d)
        for a in rng:
            new = cls[d][a] & ~cov
            opts.append((bin(new).count("1"), a))
        opts.sort(reverse=True)
        if unc - opts[0][0] - tail[i + 1] >= best[0]:
            return
        for gain, a in opts:
            if unc - gain - tail[i + 1] >= best[0]:
                break
            dfs(i + 1, cov | cls[d][a])

    dfs(0, 0)
    return best[0] if ds else 1, nodes[0]

if __name__ == "__main__":
    for a in sys.argv[1:]:
        M = int(a)
        u, n = run(M)
        print(f"{M},{u},{n}", flush=True)
