"""Float exploration (NOT rigorous) of the distortion bound under hypotheses that exclude
small moduli. Stage model (see SUMMARY.md):
  stage p, parameters delta, eta (reference-measure factor, Lemma 2.4), s (excluded m=1 weight):
     L_p <= c*eta*w * E(X - a)_+,  a = (delta/eta + s)/w,  w = 1/(p-1),  c = 1/(1-delta)
  comparison exponent at p: P(T_p >= e) = c*eta*p^-e.
"""
import sys, math, numpy as np
sys.path.insert(0, __file__.rsplit('minmod', 1)[0] + 'distortion')
import explore2 as E

def stage_params(p, excl_exps, mode):
    """excl_exps: exponents e with p^e forbidden as a modulus. mode 'sub' or 'cond'."""
    if mode == 'cond':
        allowed = sum(1.0 / p ** e for e in range(1, 60) if e not in excl_exps)
        return 1 / (1 - allowed), 1.0 / (p - 1)
    return 1.0, sum(1.0 / p ** e for e in excl_exps)

def evaluate(hyp, deltas, P1=2000, H=None, dstar=12, d0=0.27, dm=0.4, verbose=False, first=()):
    """hyp: dict p -> (excl_exps, mode). deltas: dict p -> delta (default d0)."""
    H = H or int(0.5 * P1) + 20
    qv = np.zeros(H + 1); qv[1] = 1.0
    M = np.ones(E.KMAX + 1)
    U = np.arange(H + 1, dtype=float)
    tot = 0.0; parts = {}
    seq = list(first) + [int(p) for p in E.PR if 2 < p <= P1 and int(p) not in first]
    for p in seq:
        ex, mode = hyp.get(p, ((), 'sub'))
        eta, s = stage_params(p, ex, mode)
        d = deltas.get(p, d0); c = 1 / (1 - d); w = 1.0 / (p - 1)
        a = (d / eta + s) / w
        assert a <= H
        kk = int(math.ceil(a))
        L = c * eta * w * (M[1] - a + np.sum((a - U[1:kk]) * qv[1:kk]))
        L = max(L, 0.0)
        tot += L; parts[p] = L
        g = c * eta
        qv = E.update(qv, g, p, dstar)
        for k in range(1, E.KMAX + 1): M[k] *= E.mom_mult(g, p, k)
    mid, M3 = E.mid_fast(M, P1, (), dm)
    tail = E.tail_after_1e7(M3)
    if verbose:
        print('explicit %.6f mid %.6f tail %.2e' % (tot, mid, tail))
        print(' '.join('%d:%.4f' % (p, v) for p, v in list(parts.items())[:12]))
    return tot + mid + tail, parts

HYP = {
    'H3':  {3: ((1,), 'cond')},
    'H5':  {3: ((1,), 'cond'), 5: ((1,), 'cond')},
    'H7':  {3: ((1,), 'cond'), 5: ((1,), 'cond'), 7: ((1,), 'cond')},
    'H7s': {3: ((1,), 'cond'), 5: ((1,), 'sub'), 7: ((1,), 'sub')},
    'none': {3: ((), 'cond')},  # sanity: plain odd covering (should be > 1)
}
if __name__ == '__main__':
    for name in sys.argv[1:]:
        for d0 in (0.22, 0.27, 0.32):
            v, parts = evaluate(HYP[name], {3: 0.0}, d0=d0, verbose=False)
            print(name, d0, round(v, 5), ' '.join('%d:%.4f' % kv for kv in list(parts.items())[:6]), flush=True)
