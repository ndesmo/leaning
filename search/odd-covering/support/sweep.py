# sweep k with warm starts; writes certificates for each certified k.  usage: python sweep.py MODE k0 k1 [outprefix]
# MODE: k (first k odd primes, all unbounded) | F1k (3^<=2, 5^<=1, rest unbounded) | custom supports via fastopt.slots_of
import sys, json, time
import vinf, fastopt
from vinf import primes_upto
P = primes_upto(3000); mode = sys.argv[1]; k0, k1 = int(sys.argv[2]), int(sys.argv[3])
out = sys.argv[4] if len(sys.argv) > 4 else None
init = None
for k in range(k0, k1 + 1):
    slots = fastopt.slots_of('%s=%d' % (mode, k), P)
    t = time.time(); b, s = fastopt.run(slots, init=init)
    ex, _ = vinf.certify(slots, s)
    print(mode, k, 'p_max', slots[-1][0], 'V_inf %.10f' % float(ex), 'cert' if ex < 1 else 'FAIL', '%.1fs' % (time.time() - t), flush=True)
    init = s
    if ex < 1 and out:
        json.dump({'slots': [[p, e] for p, e in slots], 'schemes': [x if x == 'cond' else [list(x[0]), x[1]] for x in s],
                   'V': str(ex)}, open('%s_%s%d.json' % (out, mode, k), 'w'), indent=1)
    if ex >= 1: break
