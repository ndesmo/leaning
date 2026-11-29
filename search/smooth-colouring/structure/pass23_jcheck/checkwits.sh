#!/bin/sh
# run ../pass21_jalpha/check_j.py on every jcnf witness in the given dirs; X = $X (default 2000)
X=${X:-2000}
for d in "$@"; do for w in $d/wit_*task_*.txt; do
  [ -f "$w" ] || continue
  echo "$w $(python ../pass21_jalpha/check_j.py $w $X | grep RESULT)"
done; done
