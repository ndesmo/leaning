"""Generic backtracking: choose m points (point 0 fixed, increasing indices) of a finite
metric space given by integer distance matrix D (P x P) with all C(m,2) distances distinct.
Returns first witness or None. Numba-compiled, iterative."""
import numpy as np, numba as nb, time

@nb.njit(cache=True)
def search(D, m, maxd, budget):
    P = D.shape[0]
    used = np.zeros(maxd + 2, np.int8)
    sel = np.zeros(m, np.int64)
    nxt = np.zeros(m, np.int64)
    sel[0] = 0; depth = 1; nxt[1] = 1
    steps = 0
    while depth >= 1:
        if depth == m:
            return sel.copy(), steps
        c = nxt[depth]
        placed = False
        while c <= P - (m - depth):
            steps += 1
            if steps > budget:
                return np.zeros(0, np.int64), -1
            ok = True
            for i in range(depth):
                d = D[sel[i], c]
                if d == 0 or used[d]:
                    ok = False; break
                used[d] = 1
                # mark temporarily; undo on failure
                if not ok: break
            if ok:
                sel[depth] = c; nxt[depth] = c + 1
                depth += 1
                if depth < m: nxt[depth] = c + 1
                placed = True
                break
            else:
                # undo the marks made before failing
                for j in range(i):
                    used[D[sel[j], c]] = 0
                c += 1
        if not placed:
            depth -= 1
            if depth >= 1:
                c = sel[depth]
                for i in range(depth):
                    used[D[sel[i], c]] = 0
                nxt[depth] = c + 1
    return np.zeros(0, np.int64), steps
