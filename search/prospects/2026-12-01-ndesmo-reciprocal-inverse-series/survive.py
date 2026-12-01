"""Reads the output of `mu12.py 12 N` saved with all final survivors (edit mu12.py's print
limit, or use this script's own search): counts, for each depth n, how many valid prefixes
of length n extend to a valid prefix of length N. Usage: python survive.py N"""
import sys, importlib.util, io, contextlib, os
N = int(sys.argv[1])
sys.argv = ["mu12.py", "12", "0"]
spec = importlib.util.spec_from_file_location("mu12", os.path.join(os.path.dirname(__file__), "mu12.py"))
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
level = [(0,)]
for n in range(1, N + 1):
    level = [s + (k,) for s in level for k in m.ext(s)]
print("prefixes at depth", N, ":", len(level))
print("n : prefixes of length n that extend to depth", N)
print(" ".join(f"{n}:{len({s[:n + 1] for s in level})}" for n in range(1, N + 1)))
# periodicity test: a_{n+p} = zeta * a_n for all n >= 1 within the window
per = 0
for s in level:
    if any(all((s[n + p] - s[n]) % 12 == (s[1 + p] - s[1]) % 12 for n in range(1, N - p + 1)) for p in range(1, N // 3)):
        per += 1
print("survivors that are twisted-periodic (a_{n+p} = zeta a_n, p <", N // 3, ") on the window:", per)
