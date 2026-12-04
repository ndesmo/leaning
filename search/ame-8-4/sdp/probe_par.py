"""Parallel rigidity probe: min and max of every free variable over the feasible set of ame_sdp2.build(...).

python probe_par.py KIND n delta MODE [comp] [marg] [stabpos] [workers=K] [slack=1e-9]
  stabpos : additionally require every orbit sum N_m = D*y_m >= 0 (necessary for stabilizer states,
            where Gamma_ab = 1 if a,b in the stabilizer group and 0 otherwise)
  slack   : blocks required >= -slack*I (keeps the problem strictly feasible for interior-point solvers)
Writes probe_<tag>.txt.
"""
import sys, os, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def worker(args):
    kind, n, delta, mode, comp, marg, stabpos, slack, idx = args
    import cvxpy as cp
    import warnings; warnings.filterwarnings('ignore')
    import io, contextlib
    from ame_sdp2 import build, opts
    with contextlib.redirect_stdout(io.StringIO()):
        y, lam, cons, psd, info = build(kind, n, delta, mode, comp, marg)
    base = cons + [P + slack * np.eye(P.shape[0]) >> 0 for P in psd]
    if stabpos:
        base.append(y >= 0)
    res = []
    c = cp.Parameter(info['nv'])
    p = cp.Problem(cp.Minimize(c @ y), base)
    for i in idx:
        v = []
        for sgn in (1, -1):
            e = np.zeros(info['nv']); e[i] = sgn; c.value = e
            try:
                p.solve(solver='CLARABEL', **opts('CLARABEL', 1e-9))
                v.append(sgn * p.value if p.status in ('optimal', 'optimal_inaccurate') else (p.status, None))
            except Exception as e:
                v.append(('error', None))
        res.append((i, info['reps'][i], info['cnt'][i], info['D'], v))
    return res


if __name__ == '__main__':
    kind, n, delta, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    fl = sys.argv[5:]
    comp, marg, stabpos = 'comp' in fl, 'marg' in fl, 'stabpos' in fl
    W = int(next((f.split('=')[1] for f in fl if f.startswith('workers=')), 16))
    slack = float(next((f.split('=')[1] for f in fl if f.startswith('slack=')), 1e-9))
    import io, contextlib
    from ame_sdp2 import build
    with contextlib.redirect_stdout(io.StringIO()):
        nv = build(kind, n, delta, mode, comp, marg)[4]['nv']
    chunks = [list(range(nv))[k::W] for k in range(W)]
    t = time.time()
    with Pool(W) as pool:
        out = sorted(sum(pool.map(worker, [(kind, n, delta, mode, comp, marg, stabpos, slack, c) for c in chunks]), []))
    tag = f'{kind}_{n}_{delta}_{mode}' + ''.join('_' + f for f in ('comp', 'marg', 'stabpos') if f in fl)
    lines = [f'# rigidity probe {tag}, slack {slack}, {nv} vars, {time.time()-t:.0f}s',
             '# rep m = (#00,#0x,#x0,#xx,#xy[,#xy_anti]) ; N = D*y = orbit sum of Gamma ; x = N/cnt = Gamma value',
             f'# {"rep":28s} {"N_min":>14s} {"N_max":>14s} {"width":>12s} {"x_min":>12s} {"x_max":>12s}']
    for i, rep, c, D, v in out:
        if all(isinstance(z, float) for z in v):
            lo, hi = v[0] * D, v[1] * D
            lines.append(f'{str(rep):30s} {lo:14.6f} {hi:14.6f} {hi-lo:12.6f} {lo/c: .5e} {hi/c: .5e}')
        else:
            lines.append(f'{str(rep):30s} {v}')
    s = '\n'.join(lines)
    print(s)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'probe_{tag}.txt'), 'w').write(s + '\n')
