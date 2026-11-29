"""Independent audit of every certificate (written from the definition, shares no code with the searches).
A set of m bit strings of length n is good if all C(m,2) Hamming distances are distinct.
usage: python audit.py   (from any directory; prints one line per set; exits nonzero on any failure)"""
import re, sys, itertools, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ham(x, y): return sum(a != b for a, b in zip(x, y))
def check(pts):
    n = len(pts[0]); assert all(len(p) == n and set(p) <= set('01') for p in pts)
    assert len(set(pts)) == len(pts)
    ds = [ham(x, y) for x, y in itertools.combinations(pts, 2)]
    # perfect: distances exactly 1..C(m,2) AND n = C(m,2) (constant coordinates would otherwise pad n)
    return n, len(set(ds)) == len(ds), sorted(ds) == list(range(1, len(ds) + 1)) and n == len(ds)
def groups(path):  # maximal runs of lines that are pure bit strings
    g = []
    for line in open(path):
        s = line.strip()
        if re.fullmatch(r'[01]+', s): g.append(s)
        else:
            if g: yield g
            g = []
    if g: yield g
bad = 0; out = []
for f in ['exact/found_8_29.txt','exact/found_8_30.txt','exact/found_9_36.txt','exact/found_10_47.txt',
          'design/m9_perfect_bits_all24.txt','design/m6_all_perfect_bits.txt','certificates.txt',
          'obstruction/found_perfect_11_55_seed3.txt','obstruction/found_perfect_9_36_seed5.txt',
          'obstruction/found_perfect_6_15_seed5.txt','obstruction/found_8_29_seed3.txt',
          'lattice/m9_d2_certificate.txt','lattice/m9_d3_sample_certificates.txt']:
    for g in groups(f):
        n, ok, perf = check(g); out.append((f, len(g), n, ok, perf)); bad += not ok
for line in open('certificates.txt'):  # prospector's format: m n STATUS then a python list of strings
    pts = re.findall(r"'([01]+)'", line)
    if pts: n, ok, perf = check(pts); out.append(('certificates.txt', len(pts), n, ok, perf)); bad += not ok
for ruler in ([0, 1, 4, 6], [0, 1, 4, 9, 11]):  # Golomb rulers -> thermometer codes (m = 4, 5)
    L = ruler[-1]; pts = ['1' * a + '0' * (L - a) for a in ruler]
    n, ok, perf = check(pts); out.append(('golomb', len(pts), n, ok, perf)); bad += not ok
for line in open('singer/certs_algebraic.txt'):
    t = line.split()
    if len(t) < 4 or not re.fullmatch(r'[01]+', t[3]): continue
    m, n, pts = int(t[1]), int(t[2]), t[3:]
    nn, ok, perf = check(pts); ok = ok and len(pts) == m and nn == n; out.append((t[0], m, n, ok, perf)); bad += not ok
from collections import Counter
for k, v in Counter(out).items(): print(*k, 'x%d' % v)
print('FAIL' if bad else 'ALL OK', len(out), 'sets'); sys.exit(1 if bad else 0)
