#!/bin/sh
# Check every SAT witness written by jdfs2 with the from-definition checker (X given as $1, default 5000).
cd "$(dirname "$0")"
X=${1:-5000}
for w in out/*/wit_task_*.txt; do
  r=$(python ../pass21_jalpha/check_j.py "$w" $X 2>&1 | tail -1)
  echo "$w :: $r"
done
