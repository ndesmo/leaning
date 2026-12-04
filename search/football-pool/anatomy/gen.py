"""Generate many SA end states. usage: python gen.py K nruns seed iters outfile
Appends one line per restart: '<holes> w1 ... wK' (words as ints, base 3, coord 0 least significant)."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper'))
from sa import run, B
K, R, seed, iters, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(float(sys.argv[4])), sys.argv[5]
for r in range(R):
    t = time.time()
    b, c = run(K, iters, 0.6, 0.15, 7919 * seed + 1000003 * r + 17, B)
    with open(out, 'a') as f:
        f.write(str(int(b)) + ' ' + ' '.join(str(int(w)) for w in sorted(c)) + '\n')
    print(r, b, round(time.time() - t, 1), flush=True)
