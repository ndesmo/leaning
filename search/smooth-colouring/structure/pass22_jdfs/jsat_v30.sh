#!/bin/sh
# jsat.py per-task reference results for validation (pass22): n = 30, split 2, all tasks.
cd "$(dirname "$0")"
J=../pass21_jalpha/jsat.py
for a in "2 3 3 2 5" "2 2 3 3 5" "2 2 5 2 3" "3 2 5 2 2" "2 1 3 1 5"; do
  t=$(echo $a | tr -d ' ')
  python $J 30 $a --split 2 --procs 1 --solver glucose4 --outdir out/jsat30_$t > logs/jsat30_$t.log 2>&1
done
