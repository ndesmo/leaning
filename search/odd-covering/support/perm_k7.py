# exploratory: does processing {3..19} in a non-increasing order help? (B' as stated uses increasing order.)
import itertools, fastopt
base = [3, 5, 7, 11, 13, 17, 19]; res = []
for tail in itertools.permutations(base[2:]):
    slots = [(3, None), (5, None)] + [(p, None) for p in tail]
    b, s = fastopt.run(slots, rounds=6); res.append((b, tail))
res.sort(); print(res[:5]); print('increasing:', [r for r in res if r[1] == tuple(base[2:])])
