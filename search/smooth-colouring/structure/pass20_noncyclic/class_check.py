#!/usr/bin/env python3
"""class_check.py -- compare the pass-19 class files with Lemma P's prediction (own code, nc20.py only).
Prediction: the minimal non-vanishing patterns W(B') of 15-sets are exactly the triples
{class(lambda), class(mu), class(lambda mu)} with lambda a nontrivial 3-character class and mu a
nontrivial 5-character class; their number is (#3-classes) x (#5-classes).  For each class witness B in
pat/*.json we recompute W(B) over ALL nontrivial classes of H and check it is such a triple."""
import json, itertools
from nc20 import comp_char_classes, vanishes
for f in ["3x3_25", "9_5x5", "3x3_5x5"]:
    p = json.load(open("../pass19_noncyclic_B/pat/%s.json" % f)); HM = p['M'][:-1]
    sl3 = [i for i, m in enumerate(HM) if m % 3 == 0]; sl5 = [i for i, m in enumerate(HM) if m % 5 == 0]
    comps = [tuple(HM[i] for i in sl3), tuple(HM[i] for i in sl5)]
    c3 = [None] + comp_char_classes(comps[0]); c5 = [None] + comp_char_classes(comps[1])
    print("H=%s: #3-classes=%d #5-classes=%d -> predicted triples %d; pass-19 classes %d, orbit sum %d (complete flag %s)"
          % (HM, len(c3) - 1, len(c5) - 1, (len(c3) - 1) * (len(c5) - 1), len(p['classes']), sum(c['orbit'] for c in p['classes']), p['complete']))
    for c in p['classes']:
        S = [[tuple(b[i] for i in sl3), tuple(b[i] for i in sl5)] for b in c['B']]
        W = [(a, b) for a, b in itertools.product(c3, c5) if (a or b) and not vanishes(comps, [a, b], S)]
        orders = sorted(((a[0] if a else 1), (b[0] if b else 1)) for a, b in W)
        trip = len(W) == 3 and sum(1 for a, b in W if a and b) == 1 and \
            any(a and b and (a, None) in W and (None, b) in W for a, b in W)
        print("   class |B|=%d: W(B) has %d classes, orders %s, is a (lambda, mu, lambda mu) triple: %s" % (len(c['B']), len(W), orders, trip))
