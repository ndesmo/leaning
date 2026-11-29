"""Independent checker (no shared code with the searches).  Reads lines
  m=.. n=.. C=.. spec=[('P', 1), ('C', 28)] pts=[(0, 22), ...]
from the given file(s); converts every point to a bit string (path coordinate x in [0,c]:
1^x 0^(c-x); cycle coordinate x in Z_{2c}: bit k = 1 iff (x-k) mod 2c < c, k = 0..c-1),
then checks from the definition that the m strings have length n and pairwise distinct Hamming
distances.  With -b also prints the bit strings.  Usage: python check_certs.py file [-b]"""
import sys, ast, re
from itertools import combinations
def bits(spec, p):
    s = ''
    for (k, c), x in zip(spec, p):
        if k == 'P':
            assert 0 <= x <= c; s += '1'*x + '0'*(c-x)
        else:
            assert 0 <= x < 2*c; s += ''.join('1' if (x-j) % (2*c) < c else '0' for j in range(c))
    return s
ok_all = True
for line in open(sys.argv[1]):
    if not line.startswith('m='): continue
    m = int(re.search(r'm=(\d+)', line).group(1)); n = int(re.search(r' n=(\d+)', line).group(1))
    spec = ast.literal_eval(re.search(r'spec=(\[.*?\])', line).group(1))
    pts = ast.literal_eval(re.search(r'pts=(\[.*\])', line).group(1))
    B = [bits(spec, p) for p in pts]
    d = [sum(a != b for a, b in zip(x, y)) for x, y in combinations(B, 2)]
    good = len(B) == m and len(set(B)) == m and all(len(x) == n for x in B) and len(set(d)) == len(d) == m*(m-1)//2 and min(d) >= 1
    ok_all &= good
    print(f"m={m} n={n} {'OK' if good else 'FAIL'} distances={sorted(d)}")
    if '-b' in sys.argv:
        for x in B: print('  ' + x)
print('ALL OK' if ok_all else 'SOME FAIL')
