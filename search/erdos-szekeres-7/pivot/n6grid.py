"""Feasibility table of (|U1|, |L1|) over Q6 sets (n=6 analogue of coupling question (b)).
Also max of each cell and of |U1|+|U2| per N. Usage: python n6grid.py timeout > n6grid.txt"""
import sys
from n6sat import query
to = float(sys.argv[1])
tag = {True: 'S', False: 'U', None: '?'}
r, _, dt = query(16, [], to); print('N=16 plain Q6:', tag[r], f'{dt:.1f}s', flush=True)
for N in range(4, 16):
    row = []
    for u in range(N + 1):
        r, _, dt = query(N, [('U1', '>=', u), ('L1', '>=', N - u)], to)
        row.append(f"{u}:{tag[r]}")
    print(f"N={N} |U1|=u feasibility:", ' '.join(row), flush=True)
for N in (13, 14, 15):
    for name in ['U2', 'L2', 'a', 'b', 'c', 'd', ('U1', 'U2'), ('L1', 'L2')]:
        best = None; status = ''
        for v in range(1, 2 * N + 1):
            r, _, dt = query(N, [(name, '>=', v)], to)
            if r: best = v
            else:
                status = tag[r]; break
        print(f"N={N} max {name} = {best} (next: {status})", flush=True)
