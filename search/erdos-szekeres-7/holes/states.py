"""states.py: Schroeder states F(v) and hole sets of a signotope (cup=True triple, check.py convention)."""
import itertools, json, sys
def load(path):
    d = json.load(open(path)); N = d['N']
    trip = list(itertools.combinations(range(N), 3))
    return N, {t: d['sig'][k] == '1' for k, t in enumerate(trip)}
def pair_ranks(N, s):
    cup = {}; cap = {}
    for j in range(N):
        for i in range(j):
            cu = ca = 2
            for h in range(i):
                if s[(h, i, j)]: cu = max(cu, cup[(h, i)] + 1)
                else: ca = max(ca, cap[(h, i)] + 1)
            cup[(i, j)] = cu; cap[(i, j)] = ca
    return cup, cap
def states(N, s, R=4, B=3):
    cup, cap = pair_ranks(N, s)
    out = []
    for v in range(N):
        cells = [(cup[(u, v)] - 1, cap[(u, v)] - 1) for u in range(v)]
        h = tuple(max([b for (r, b) in cells if r >= c] + [0]) for c in range(1, R + 1))  # column heights, cup rank 1..R
        out.append(h)
    return out
def all_states(R=4, B=3):
    return [h for h in itertools.product(range(B + 1), repeat=R) if all(h[i] >= h[i + 1] for i in range(R - 1))]
def holes(N, s):
    st = states(N, s)
    assert len(set(st)) == N, 'states not injective'
    return sorted(set(all_states()) - set(st))
if __name__ == '__main__':
    N, s = load(sys.argv[1]); print(holes(N, s))
