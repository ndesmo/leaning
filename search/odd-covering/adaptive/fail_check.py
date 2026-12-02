# For every odd abundant L <= N where Lemma A fails (best V >= 1), compute V_adapt (Lemma B, hybrid
# options) and its exact rational value. Writes bulk/fail_check_<N>.txt.
import sys, os
import importlib.util
from crit import optimise, exact
_sp = importlib.util.spec_from_file_location('lpcrit', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lp', 'crit.py'))
lpcrit = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(lpcrit)
N = int(float(sys.argv[1])); xs = lpcrit.odd_abundant(N)
fails = [(L, fac) for L, fac in xs if lpcrit.best(fac)[0] >= 1]
print('odd abundant L <= N:', len(xs), ' Lemma A failures:', len(fails), flush=True)
os.makedirs('bulk', exist_ok=True); worst = 0
with open('bulk/fail_check_%s.txt' % sys.argv[1], 'w') as f:
    for L, fac in fails:
        b, s = optimise(fac); ex = exact(fac, s); worst = max(worst, ex)
        line = '%d %s V_adapt=%.6f exact=%s schemes=%s' % (L, fac, float(ex), ex, s); f.write(line + '\n')
        print(line, flush=True)
print('max exact V_adapt over Lemma-A failures: %.6f (%s)' % (float(worst), 'all certified' if worst < 1 else 'NOT all'))
