# Sanity: for a certificate, finite exponent profiles (E,...,E) evaluated by ../floor/search.py's V (separate code,
# finite exponents) must be <= V_inf and increase to it as E grows.
import sys, json, importlib.util
from fractions import Fraction as F
spec = importlib.util.spec_from_file_location('fs', '../floor/search.py'); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
cert = json.load(open(sys.argv[1])); Vinf = F(cert['V'])
assert [p for p, _ in cert['slots']] == fs.P[:len(cert['slots'])], 'slot primes must be the first odd primes'
for E in ([int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [1, 2, 3, 5, 8, 12, 20, 30]):
    prof = []; schs = []
    for (p, e), s in zip(cert['slots'], cert['schemes']):
        ee = E if e is None else min(e, E); prof.append(ee)
        if s == 'cond': schs.append('cond')
        else:
            caps, tail = s; cc = (list(caps) + [tail] * 100)[:ee]; schs.append(tuple(cc))
    v = fs.V(prof, schs, one=F(1))[0]
    print('E=%2d  V_E = %.10f  <= V_inf %.10f : %s' % (E, float(v), float(Vinf), v <= Vinf))
