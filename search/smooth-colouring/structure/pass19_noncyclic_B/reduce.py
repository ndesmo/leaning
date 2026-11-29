#!/usr/bin/env python3
"""reduce.py PATJSON -- quotient reduction of each pattern class (README section 4).
For class Z with W = X minus Z: K = intersection of ker(chi) over chi in W (computed as the common kernel
of the kernel tuples), Q = H/K.  Prints |K|, |Q|, the invariant factors of Q, and which character classes
of Q (= kernel tuples containing K) lie outside W."""
import sys, json, itertools
from common import Group
p = json.load(open(sys.argv[1])); g = Group(tuple(p['M']))
def ker(kt):
    parts = [g.comps[q].kers[kt[q]][2] for q in range(len(kt))]
    return parts
for ci, c in enumerate(p['classes']):
    W = [g.X[i] for i in range(len(g.X)) if i not in c['Z']]
    K = [set(g.comps[q].els) for q in range(len(g.comps))]
    for kt in W:
        for q, kq in enumerate(ker(kt)): K[q] &= kq
    sizes = [len(k) for k in K]; nK = 1
    for s in sizes: nK *= s
    Qchars = [kt for kt in g.X if all(K[q] <= g.comps[q].kers[kt[q]][2] for q in range(len(kt)))]
    # Q cyclic iff each Sylow of Q cyclic iff #order-p char classes of each Q_p <= 1
    cyc = True
    for q in range(len(g.comps)):
        ords = [g.comps[q].kers[kt[q]][0] for kt in Qchars if all(kt[r] == 0 for r in range(len(kt)) if r != q)]
        from common import spf
        if sum(1 for d in ords if d > 1 and spf(d) == d) > 1: cyc = False
    extra = [kt for kt in Qchars if kt not in W]
    print("class %d: |W|=%d |K|=%d (Sylow %s) |Q|=%d Q cyclic=%s; Q-char classes not in W: %s" % (ci, len(W), nK, sizes, g.nH // nK, cyc, extra))
