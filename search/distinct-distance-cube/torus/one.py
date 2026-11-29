"""Run the exhaustive backtracking (bt.search) on one product space.
Usage: python one.py m K1 c1 K2 c2 budget     (K = P path of length c, or C cycle Z_{2c}); cost = c1+c2"""
import sys
from prod import try_space
from math import comb
m = int(sys.argv[1]); k1, c1, k2, c2 = sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
r = try_space(m, k1, c1, k2, c2, int(float(sys.argv[6])))
print(f"m={m} n={c1+c2} C={comb(m,2)} {k1}{c1}x{k2}{c2}: {r}", flush=True)
