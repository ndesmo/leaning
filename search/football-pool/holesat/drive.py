"""usage: python drive.py n M spec solver timeout_s [enc]  -- runs run.py in a child with a hard kill (pysat holds the GIL)."""
import subprocess, sys, time
a = sys.argv[1:]; tmo = float(a[4]); t0 = time.time()
try:
    r = subprocess.run([sys.executable, 'run.py'] + a, capture_output=True, text=True, timeout=tmo + 20)
    print(r.stdout.strip() or r.stderr.strip()[-300:])
except subprocess.TimeoutExpired:
    print(f'n={a[0]} M={a[1]} holes={a[2]} solver={a[3]} TIMEOUT time>={time.time()-t0:.0f}s')
