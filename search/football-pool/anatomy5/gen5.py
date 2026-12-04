"""SA end states at length n. usage: python gen5.py N K nruns seed iters outfile [T0 T1]
Appends one line per restart: '<holes> w1 ... wK'."""
import sys, time
from lib5 import run, ballarr
N, K, R, seed, iters, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(float(sys.argv[5])), sys.argv[6]
T0, T1 = (float(sys.argv[7]), float(sys.argv[8])) if len(sys.argv) > 8 else (0.6, 0.15)
B = ballarr(N)
t = time.time()
with open(out, 'a') as f:
    for r in range(R):
        b, c = run(K, iters, T0, T1, 7919 * seed + 1000003 * r + 17, B, N)
        f.write(str(int(b)) + ' ' + ' '.join(str(int(w)) for w in sorted(c)) + '\n'); f.flush()
print('done', R, round(time.time() - t, 1), flush=True)
