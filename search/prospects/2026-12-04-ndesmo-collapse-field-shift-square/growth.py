"""Beam-search upper bounds for rt(p) on a sample of primes, with rt/log2(p).
Usage: python growth.py WIDTH p1 p2 ..."""
import sys, math
from collapse_np import beam, check
width = int(sys.argv[1])
for p in map(int, sys.argv[2:]):
    L, w = beam(p, width)
    assert check(p, w)
    print(p, L, round(L / math.log2(p), 2), round(L / math.log2(p) ** 2, 2), w.count("s"), flush=True)
