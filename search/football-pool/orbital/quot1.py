"""Order-3 translation quotient at n: L=<v>. Feasibility of sum z <= M with symmetry breaking z_0 = max."""
import sys, json, time
from ortools.sat.python import cp_model
from orbital import orbit_system
n = int(sys.argv[1]); spec = sys.argv[2]; M = int(sys.argv[3]); tl = float(sys.argv[4]); W = int(sys.argv[5])
gens, orb, size, A = orbit_system(n, spec)
m = cp_model.CpModel()
z = [m.NewIntVar(0, size[O], f"z{O}") for O in range(len(size))]
for O in range(len(size)):
    m.Add(sum(cf * z[Op] for Op, cf in A[O].items()) >= size[O])
m.Add(sum(z) <= M)
o0 = orb[0]
for v in z: m.Add(z[o0] >= v)   # translation transitivity on orbits: WLOG orbit of 0 holds a max
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = W
t = time.time(); st = s.Solve(m)
print(json.dumps(dict(n=n, spec=spec, M=M, status=s.StatusName(st), time=round(time.time()-t, 1))))
