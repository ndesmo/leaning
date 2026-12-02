"""Recompute the Foster-Szabo upper bound for the area of a unit-diameter n-gon (even n)
and the area of the regular n-gon of unit diameter.  Run: python bounds.py"""
import math

for n in (6, 8, 10, 12, 14, 16):
    ub = (n / 2) * math.sin(math.pi / n) - ((n - 1) / 2) * math.tan(math.pi / (2 * n - 2))
    reg = (n / 8) * math.sin(2 * math.pi / n)
    print(f"n={n:2d}  Foster-Szabo upper bound {ub:.10f}  regular n-gon {reg:.10f}")
