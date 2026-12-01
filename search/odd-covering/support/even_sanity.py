# Sanity: S = {2,3} and {2,3,5} carry genuine coverings (lcm 12, 24, ...), so every unbounded-exponent B' scheme
# must give V_inf >= 1. Enumerates tree schemes (levels 1..3 explicit, then tail) at every prime; cond at 2 is
# impossible for unbounded exponent (w = 1).
import itertools
from vinf import V
def schemes(p, J=3):
    for caps in itertools.product(range(p), repeat=J):
        for tail in range(p - 1): yield (caps, tail)
for S in ([2, 3], [2, 3, 5]):
    slots = [(p, None) for p in S]; best = None
    pools = [list(schemes(p, 3 if p < 5 else 2)) for p in S]
    if len(S) == 3: pools[2] = [((a, b), t) for a in range(5) for b in range(5) for t in range(4)]
    for combo in itertools.product(*pools):
        v = V(slots, list(combo))[0]
        if best is None or v < best[0]: best = (v, combo)
    print(S, 'min V_inf over', 'schemes = %.6f' % best[0], best[1], 'OK (>= 1)' if best[0] >= 1 - 1e-12 else 'VIOLATION')
