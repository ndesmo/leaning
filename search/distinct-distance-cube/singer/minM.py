"""Least even M admitting an m-element Sidon set mod M (ordered differences distinct; implies M/2 not a difference).
Backtracking, 0 in A, elements increasing. Writes witnesses."""
import sys, time
def search(m, M, tl):
    t0 = time.time()
    A = [0]; used = bytearray(M); used[0] = 1
    used[M//2] = 1  # difference M/2 forbidden (it equals its negative)
    res = None
    def rec(start):
        nonlocal res
        if time.time() - t0 > tl: raise TimeoutError
        if len(A) == m: res = A[:]; return True
        # symmetry: second element <= ... (skip, simple)
        for x in range(start, M - (m - len(A)) + 1):
            ds = []
            okk = True
            for a in A:
                d = (x - a) % M; e = M - d
                if used[d] or used[e] or d == e: okk = False; break
                ds.append(d); ds.append(e)
            if not okk: continue
            # check new diffs mutually distinct
            if len(set(ds)) != len(ds): continue
            for d in ds: used[d] = 1
            A.append(x)
            if rec(x + 1): return True
            A.pop()
            for d in ds: used[d] = 0
        return False
    rec(1)
    return res
if __name__ == "__main__":
    for m in range(3, int(sys.argv[1]) + 1):
        M = m * (m - 1) + 2
        if M % 2: M += 1
        while True:
            try:
                r = search(m, M, float(sys.argv[2]))
            except TimeoutError:
                print(m, M, "TIMEOUT", flush=True); r = "T"
            if r and r != "T":
                print(m, M, "n=", M // 2, r, flush=True); break
            if r is None: print(m, M, "none", flush=True)
            M += 2
