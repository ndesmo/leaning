"""Driver: python runall.py QTY N t timeout_s [seed]. Runs popsearch in subprocess with hard timeout; saves cert on SAT."""
import subprocess, sys, json, os
here = os.path.dirname(os.path.abspath(__file__))
def run(qty, N, t, to, seed=0):
    try:
        p = subprocess.run([sys.executable, os.path.join(here, 'popsearch.py'), qty, str(N), str(t), str(seed)],
                           capture_output=True, text=True, timeout=to)
    except subprocess.TimeoutExpired:
        return 'TIMEOUT'
    if p.returncode: return 'ERR ' + p.stderr[-300:]
    d = json.loads(p.stdout.strip().splitlines()[-1])
    if d['status'] == 'SAT':
        fn = os.path.join(here, 'certs', f'pop_{qty}_N{N}_t{t}.json')
        json.dump(d, open(fn, 'w'))
        return 'SAT ' + fn
    return 'UNSAT'
if __name__ == '__main__':
    a = sys.argv
    print(a[1:], run(a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]) if len(a) > 5 else 0), flush=True)
