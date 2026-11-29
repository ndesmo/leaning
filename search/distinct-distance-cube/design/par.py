"""Parallel driver: python par.py m k nproc  -> runs ksearch.search_one over all sorted weight vectors."""
import sys, time, numpy as np
from multiprocessing import Pool
def work(args):
    m, k, chunk = args
    from ksearch import search_one
    n = m*(m-1)//2
    res = []
    out = np.zeros((50, m+k), np.int64)
    for p in chunk:
        no = np.zeros(1, np.int64)
        f = search_one(m, n, k, np.array(p, np.int64), 10**9, out, no)
        if f: res.append((p, f, out[:min(f,50)].tolist()))
    return res
if __name__ == "__main__":
    from ksearch import partitions
    m, k, P = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    n = m*(m-1)//2
    ps = list(partitions(n, k))
    chunks = [ps[i::P*4] for i in range(P*4)]
    t = time.time()
    with Pool(P) as pool:
        allr = [r for rr in pool.imap_unordered(work, [(m,k,c) for c in chunks]) for r in rr]
    tot = sum(f for _, f, _ in allr)
    print(f"m={m} k={k} n={n}: {len(ps)} weight vectors, {tot} solutions, {time.time()-t:.0f}s")
    for p, f, rows in allr:
        print("weights", p, "count", f)
        for row in rows[:5]:
            print("  SOL", " ".join(format(int(x), f"0{k}b") for x in row[:m]))
