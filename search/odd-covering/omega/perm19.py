"""Float (NOT rigorous): does another processing order (3 first) help for S={3,...,19}?"""
import itertools
exec(open('downset.py').read().split('k = int')[0])
S = [5, 7, 11, 13, 17, 19]
res = []
for perm in itertools.permutations(S):
    o = list(perm); H = 2 * 19 + 2
    v = min(total_order(o, [x] * 6, H) for x in (0.3, 0.4, 0.5))
    res.append((v, o))
res.sort()
for v, o in res[:8]:
    w, a = bnd(o, 0.5)
    print(o, "screen %.4f optimised %.5f" % (v, w), [round(x, 2) for x in a], flush=True)
