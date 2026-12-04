# run one support with warm start from an existing certificate (prefix), write certificate if V<1.
# usage: python direct.py SPEC init_cert.json out.json [rounds]
import sys, json, time
import vinf, fastopt
P = vinf.primes_upto(3000); spec, ini, out = sys.argv[1:4]; rounds = int(sys.argv[4]) if len(sys.argv) > 4 else 40
slots = fastopt.slots_of(spec, P)
c = json.load(open(ini)); init = [s if s == 'cond' else (tuple(s[0]), s[1]) for s in c['schemes']][:len(slots)]
t = time.time(); b, s = fastopt.run(slots, init=init, rounds=rounds, log=True)
ex, _ = vinf.certify(slots, s)
print(spec, 'V_inf %.10f' % float(ex), 'cert' if ex < 1 else 'FAIL', '%.1fs' % (time.time() - t), flush=True)
if ex < 1:
    json.dump({'slots': [[p, e] for p, e in slots], 'schemes': [x if x == 'cond' else [list(x[0]), x[1]] for x in s], 'V': str(ex)}, open(out, 'w'), indent=1)
