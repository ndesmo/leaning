"""Task 2: codes invariant under tau:(v,a) -> (sigma v, a+1), sigma an order-|1,3| isometry of F_3^5.
Then C = {(sigma^a v, a): v in A_0}, |C| = 3|A_0|, and C covers iff every v in F_3^5 lies in
B(A_0) u sigma A_0 u sigma^2 A_0, i.e. A_0 is a set cover with sets S(u) = B(u) u {sigma u, sigma^2 u}.

Conjugacy classes of sigma in S3 wr S5 with sigma^3 = 1 (coordinate perm pi has cycle type 1^5 or 3.1^2;
a fixed coordinate carries id or a 3-cycle; a 3-cycle of pi must have cycle product id, conjugate to all-id):
  T0           identity (order 1)
  Tk, k=1..5   pi = id, coordinates 0..k-1 carry x -> x+1
  Pk, k=0..2   pi = (0 1 2), coords 3..3+k-1 carry x -> x+1
usage: python sym.py sa                -> numba SA, min holes at |A_0| = 24 for each class
       python sym.py cp CLASS SECONDS WORKERS MODE   (MODE = eq24 | min)  -> CP-SAT, appends to bulk/sym_results.jsonl
"""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
N = 5; W = 3 ** N

def dig(w): return [(w // 3 ** i) % 3 for i in range(N)]
def num(d): return sum(x * 3 ** i for i, x in enumerate(d))
def ball(w):
    d = dig(w); out = [w]
    for i in range(N):
        for e in range(3):
            if e != d[i]: dd = d[:]; dd[i] = e; out.append(num(dd))
    return out

def make_sigma(name):
    perm = list(range(N)); shift = [0] * N
    if name[0] == 'T': k = int(name[1:]); shift[:k] = [1] * k
    else:
        k = int(name[1:]); perm = [1, 2, 0, 3, 4]; shift[3:3 + k] = [1] * k
    def s(w):
        d = dig(w); out = [0] * N
        for i in range(N): out[perm[i]] = (d[i] + shift[i]) % 3
        return num(out)
    return s

CLASSES = ['T0', 'T1', 'T2', 'T3', 'T4', 'T5', 'P0', 'P1', 'P2']

def cover_sets(name):
    s = make_sigma(name)
    for w in range(W): assert s(s(s(w))) == w
    return [sorted(set(ball(u)) | {s(u), s(s(u))}) for u in range(W)], s

def full_code(A0, s):
    C = []
    for v in A0:
        C += [dig(v) + [0], dig(s(v)) + [1], dig(s(s(v))) + [2]]
    return [''.join(map(str, c)) for c in C]

def cp(name, secs, workers, mode):
    from ortools.sat.python import cp_model
    S, s = cover_sets(name)
    m = cp_model.CpModel(); x = [m.NewBoolVar(f'x{u}') for u in range(W)]
    cov = [[] for _ in range(W)]
    for u in range(W):
        for v in S[u]: cov[v].append(u)
    for v in range(W): m.AddBoolOr([x[u] for u in cov[v]])
    if mode == 'eq24': m.Add(sum(x) == 24)
    else: m.Add(sum(x) <= 26); m.Minimize(sum(x))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = secs; sol.parameters.num_workers = workers
    t = time.time(); st = sol.Solve(m); el = time.time() - t
    rec = dict(cls=name, mode=mode, status=sol.StatusName(st), time=round(el, 1), workers=workers)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        A0 = [u for u in range(W) if sol.Value(x[u])]
        rec['best'] = len(A0); rec['A0'] = A0
        if mode == 'min': rec['bound'] = sol.BestObjectiveBound()
        open(os.path.join(HERE, 'bulk', f'sym_{name}_{mode}_{len(A0)}.txt'), 'w').write('\n'.join(full_code(A0, s)) + '\n')
    elif mode == 'min': rec['bound'] = sol.BestObjectiveBound()
    print(json.dumps({k: v for k, v in rec.items() if k != 'A0'}), flush=True)
    with open(os.path.join(HERE, 'bulk', 'sym_results.jsonl'), 'a') as f: f.write(json.dumps(rec) + '\n')

def sa_one(name, restarts=8, iters=1_500_000):
    import numba as nb
    @nb.njit(cache=True)
    def run(K, S, iters, T0, T1, seed):
        np.random.seed(seed); Wn = S.shape[0]; L = S.shape[1]
        cnt = np.zeros(Wn, np.int32); inC = np.zeros(Wn, np.bool_); code = np.zeros(K, np.int32); k = 0
        while k < K:
            w = np.random.randint(Wn)
            if not inC[w]:
                inC[w] = True; code[k] = w; k += 1
                for j in range(L):
                    if S[w, j] >= 0: cnt[S[w, j]] += 1
        holes = 0
        for w in range(Wn):
            if cnt[w] == 0: holes += 1
        best = holes
        for it in range(iters):
            T = T0 * (T1 / T0) ** (it / iters)
            i = np.random.randint(K); old = code[i]; new = np.random.randint(Wn)
            if inC[new]: continue
            d = 0
            for j in range(L):
                y = S[old, j]
                if y >= 0:
                    cnt[y] -= 1
                    if cnt[y] == 0: d += 1
            for j in range(L):
                y = S[new, j]
                if y >= 0:
                    if cnt[y] == 0: d -= 1
                    cnt[y] += 1
            if d <= 0 or np.random.random() < np.exp(-d / T):
                inC[old] = False; inC[new] = True; code[i] = new; holes += d
                if holes < best:
                    best = holes
                    if best == 0: break
            else:
                for j in range(L):
                    y = S[new, j]
                    if y >= 0: cnt[y] -= 1
                for j in range(L):
                    y = S[old, j]
                    if y >= 0: cnt[y] += 1
        return best
    S, _ = cover_sets(name)
    A = -np.ones((W, 13), np.int32)
    for u in range(W): A[u, :len(S[u])] = S[u]
    res = {}
    for K in (24, 25):
        res[K] = sorted(run(K, A, iters, 1.0, 0.1, r) for r in range(restarts))
    return name, res

def sa_all():
    import multiprocessing as mp
    with mp.Pool(9) as p:
        for name, res in p.imap(sa_one, CLASSES):
            print('SA', name, ' '.join(f'K={K}: min holes {min(v)} all {v}' for K, v in res.items()), flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'sa': sa_all()
    else: cp(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
