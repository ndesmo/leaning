"""MIP models for football pool K3(n,1). usage:
 mip.py opt N [solver]            minimise sum x
 mip.py feas N M [P] [solver] [tl] feasibility sum<=M; slice(0,0)=P if P given (all slices>=P), else slice(0,0)<=floor(M/3) and all slices>=slice(0,0)
"""
import sys, time, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
import numpy as np

def build_highs(n, M=None, P=None, tl=1800, threads=22, opt=False):
    import highspy
    h = highspy.Highs(); N = 3**n
    h.setOptionValue('threads', threads); h.setOptionValue('time_limit', float(tl))
    h.setOptionValue('log_file', f'bulk/highs_n{n}_M{M}_P{P}_{int(opt)}.log'); h.setOptionValue('mip_rel_gap', 0.0)
    inf = highspy.kHighsInf
    for w in range(N): h.addVar(0, 1)
    for w in range(N): h.changeColIntegrality(w, highspy.HighsVarType.kInteger)
    for w in range(N):
        b = ball(w, n); h.addRow(1, inf, len(b), np.array(b, dtype=np.int32), np.ones(len(b)))
    allc = np.arange(N, dtype=np.int32)
    if opt:
        for w in range(N): h.changeColCost(w, 1.0)
        return h
    h.addRow(0, M, N, allc, np.ones(N))
    sl = lambda i, a: np.array([w for w in range(N) if (w//3**i) % 3 == a], dtype=np.int32)
    s00 = sl(0, 0)
    if P is not None:
        h.addRow(P, P, len(s00), s00, np.ones(len(s00)))
        for i in range(n):
            for a in range(3):
                if (i, a) != (0, 0):
                    s = sl(i, a); h.addRow(P, inf, len(s), s, np.ones(len(s)))
    else:
        h.addRow(-inf, M//3, len(s00), s00, np.ones(len(s00)))
        for i in range(n):
            for a in range(3):
                if (i, a) != (0, 0):
                    s = sl(i, a)
                    co = {}
                    for w in s: co[int(w)] = co.get(int(w), 0) + 1.0
                    for w in s00: co[int(w)] = co.get(int(w), 0) - 1.0
                    co = {k: v for k, v in co.items() if v != 0}
                    idx = np.array(list(co.keys()), dtype=np.int32); val = np.array(list(co.values()))
                    h.addRow(0, inf, len(idx), idx, val)
    return h

def run(h):
    t = time.time(); h.run(); dt = time.time() - t
    info = h.getInfo()
    print('status', h.modelStatusToString(h.getModelStatus()), 'time %.1f' % dt, 'obj', info.objective_function_value,
          'bound', info.mip_dual_bound, 'gap', info.mip_gap, 'nodes', info.mip_node_count, flush=True)

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'opt':
        run(build_highs(int(a[2]), opt=True))
    else:
        n, M = int(a[2]), int(a[3]); P = int(a[4]) if len(a) > 4 and a[4] != '-' else None
        tl = float(a[5]) if len(a) > 5 else 1800
        run(build_highs(n, M, P, tl))
