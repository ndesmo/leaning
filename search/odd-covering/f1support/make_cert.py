"""Write an exact certificate JSON using the SEARCH code (f1dp.run).
usage: python make_cert.py out.json 3,5,7,... d5,d7,... [g95|c1]"""
import json, sys
from fractions import Fraction as F
from f1dp import run, STARTS, CAPS

out = sys.argv[1]
S = [int(t) for t in sys.argv[2].split(",")]
ds = [F(t) for t in sys.argv[3].split(",")]
start = sys.argv[4] if len(sys.argv) > 4 else "g95"
caps = {p: h for p, h in CAPS.items() if p in S}
U = run(S, ds, start, caps=caps)
json.dump({"family": "F1: v3(Q)<=2, v5(Q)<=1", "primes": S, "caps": {str(p): h for p, h in caps.items()},
           "deltas": [str(d) for d in ds], "start": {str(d): str(v) for d, v in STARTS[start].items()},
           "start_name": start, "theta_scale": "1", "U": str(U), "U_float": float(U)},
          open(out, "w"), indent=1)
print(out, float(U), "<1" if U < 1 else ">=1")
