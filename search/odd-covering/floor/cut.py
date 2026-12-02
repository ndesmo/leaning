# Restrict a certificate file to entries with N_e <= X:  python cut.py in.json X out.json
import json, math, sys
from search import P
d = json.load(open(sys.argv[1])); X = int(sys.argv[2])
c = [e for e in d['certs'] if math.prod(P[i]**x for i, x in enumerate(e[0])) <= X]
json.dump({'X': X, 'mode': d['mode'], 'certs': c}, open(sys.argv[3], 'w')); print(len(c))
