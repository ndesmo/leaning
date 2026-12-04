"""rt(p): length of the shortest word in the letters a: x -> x+1 and s: x -> x^2 that maps
all of Z/p to one point (exact, breadth-first over image sets).
Usage: python collapse.py PMAX [layer_cap]"""
import sys

def rt(p, cap):
    sq = [x * x % p for x in range(p)]
    start = frozenset(range(p))
    layer = {start: ""}
    seen = {start}
    L = 0
    while layer:
        for S, w in layer.items():
            if len(S) == 1:
                return L, w
        if len(layer) > cap:
            return None, len(layer)
        nxt = {}
        for S, w in layer.items():
            for T, c in ((frozenset((x + 1) % p for x in S), "a"), (frozenset(sq[x] for x in S), "s")):
                if T not in seen:
                    seen.add(T)
                    nxt[T] = w + c
        layer = nxt
        L += 1
    return None, 0

if __name__ == "__main__":
    pmax = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
    for p in range(3, pmax + 1):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            L, w = rt(p, cap)
            print(p, L, w, flush=True)
