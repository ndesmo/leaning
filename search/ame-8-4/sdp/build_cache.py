"""Build and pickle the symmetry-reduced block polynomials (slow for ququart n=8)."""
import sys, pickle, time
sys.path.insert(0, __import__('os').path.dirname(__file__))
from ame_sdp import site_model, blocks
kind, n = sys.argv[1], int(sys.argv[2])
t = time.time()
bl = blocks(site_model(kind), n)
bl = [(lab, [[dict(e) for e in row] for row in Mx]) for lab, Mx in bl]
pickle.dump(bl, open(f'blocks_{kind}_{n}.pkl', 'wb'))
print(kind, n, len(bl), 'blocks', time.time() - t, 's')
