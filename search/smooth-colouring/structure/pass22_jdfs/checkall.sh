#!/bin/sh
# check every jdfs SAT witness of the n = 30 / 105 validation runs with pass21 check_j.py (X = 2000)
cd "$(dirname "$0")"
for w in out/v30_*/wit_task_*.txt out/f105_*/wit_task_*.txt; do
  echo "$w $(python ../pass21_jalpha/check_j.py $w 2000 | grep RESULT)"
done
