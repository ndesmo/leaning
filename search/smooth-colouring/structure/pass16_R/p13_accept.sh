#!/bin/sh
# Acceptance control: every pass-13 n=30 tiling on H = Z4 x Z9 (cyclic case) is fed to
#  (a) check_r.py (shape test + tiling with the grid B + colouring to X=600) and
#  (b) rsearch --fix (all 10 primes forced, --alllarge): the search must report FOUND.
# Usage (from this directory): sh p13_accept.sh > out/p13_accept.out
mkdir -p tmp
python - <<'PY'
import json, glob
from sympy import primerange
k = 0
for f in sorted(glob.glob('../pass13_mixed/exp2_n30_4x9_*.json')):
    d = json.load(open(f))
    assert d['dims'] == [4, 9] and d['p'] == 2 and d['q'] == 3 and d['r'] == 5
    for s in d['sols']:
        ps = list(primerange(2, 31))
        toks = " ".join(f"{l}={a},{b},{c}" for l, (a, b, c) in zip(ps, s['phi']))
        open(f"tmp/t{k:04d}.txt", "w").write(f"30 2 3 5\n{toks}\n# from {f}\n")
        k += 1
print("wrote", k, "tilings")
PY
na=0; nr=0; fa=0; fr=0
for t in tmp/t*.txt; do
  if python check_r.py $t 600 > tmp/chk.out 2>&1; then na=$((na+1)); ty=$(grep types tmp/chk.out | awk '{print $NF}'); else nr=$((nr+1)); ty=REJ; fi
  if ./rsearch.exe 30 2 3 5 --alllarge --fix $t | tail -1 | grep -q FOUND; then fa=$((fa+1)); s=FOUND; else fr=$((fr+1)); s=NONE; fi
  echo "$t check_r=$ty rsearch=$s"
done
echo "SUMMARY check_r accepted=$na rejected=$nr ; rsearch FOUND=$fa NONE=$fr"
