#!/bin/sh
# count controls: cpsat_c --count (full mode, all solutions) vs pass14_c22/brute_c.py (run from this directory)
for c in "6 2 1 3 1 1" "6 2 2 3 2 1" "30 2 1 3 1 5" "30 3 1 5 1 2" "30 2 2 3 1 5" "30 2 1 3 2 5" "30 3 2 5 1 2" "30 2 2 3 2 5" "30 3 2 5 2 2"; do
  python cpsat_c.py $c --count --reduced --table | tail -1
  python ../pass14_c22/brute_c.py $c 1
done
