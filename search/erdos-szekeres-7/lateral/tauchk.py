"""Independent: list all 6-cups of a signotope witness and compute exact min transversal; also E (last points) and right roots."""
import sys, json, itertools
d = json.load(open(sys.argv[1])); N = d['N']; bits = d['sig']
s = {t: bits[k] == '1' for k, t in enumerate(itertools.combinations(range(N), 3))}
cups = [I for I in itertools.combinations(range(N), 6) if all(s[I[r:r+3]] for r in range(4))]
tau = next(k for k in range(N+1) if any(all(set(T) & set(I) for I in cups) for T in itertools.combinations(range(N), k)))
E = sorted({I[-1] for I in cups})
rr = [v for v in range(N) if all(s[(v, x, y)] for x, y in itertools.combinations(range(v+1, N), 2))]
print(f"N={N} #6cups={len(cups)} tau={tau} lastpoints={E} rightroots={rr}")
