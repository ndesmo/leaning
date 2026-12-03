"""Checks the ceiling witnesses quoted in SUMMARY.md.
(1) block-size grid A = [[6,6,8],[8,6,6],[6,8,6]] (M = 60) satisfies every aggregate constraint used:
    block: 81 - 9 a_ij <= sum of 4 rook-neighbour sizes;
    slice: there is an explicit set S in H(5,3) with block profile (6,6,8) whose per-block uncovered counts
    are (14,14,12) <= the caps (sum of the two other blocks in the same column) -- the other rows/columns
    are cyclic shifts of the same pattern.
(2) the multiplicity vector in bulk/kvec.txt (if present) satisfies sum_{y~x} k_y >= f(k_x)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
A = [[6, 6, 8], [8, 6, 6], [6, 8, 6]]
for i in range(3):
    for j in range(3):
        nb = sum(A[k][j] for k in range(3) if k != i) + sum(A[i][l] for l in range(3) if l != j)
        assert 81 - 9 * A[i][j] <= nb
S = [8, 13, 36, 52, 57, 74, 96, 100, 110, 129, 142, 149, 162, 185, 191, 193, 195, 206, 226, 240]
cov = set(v for s in S for v in ball(s, 5))
prof = [sum(1 for s in S if s // 81 == j) for j in range(3)]
v = [sum(1 for w in range(81 * j, 81 * j + 81) if w not in cov) for j in range(3)]
print("row witness profile", prof, "uncovered per block", v, "total", sum(v))
def check_line(line, cap_line_pairs):
    pass
# rows: row i has profile A[i]; cap for block (i,j) = sum_{k != i} A[k][j]
for name, lines, caps in (("rows", A, [[sum(A[k][j] for k in range(3) if k != i) for j in range(3)] for i in range(3)]),
                          ("cols", [[A[k][j] for k in range(3)] for j in range(3)],
                           [[sum(A[i][l] for l in range(3) if l != j) for i in range(3)] for j in range(3)])):
    for t in range(3):
        # find cyclic shift r with line == shift(prof) and v shifted <= caps
        ok = any(all(lines[t][(j + r) % 3] == prof[j] and v[j] <= caps[t][(j + r) % 3] for j in range(3)) for r in range(3))
        print(name, t, lines[t], "caps", caps[t], "realised by cyclic shift of witness:", ok)
        assert ok
if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kvec60.txt")):
    k = list(map(int, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kvec60.txt")).read().split()))
    f = lambda t: [9, 4, 1][t] if t < 3 else 0
    assert all(sum(k[y] for y in ball(x, 4) if y != x) >= f(k[x]) for x in range(81))
    print("kvec feasible for multiplicity relaxation, total", sum(k))
print("all checks passed")
