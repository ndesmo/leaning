#!/bin/sh
# cover.exe counts vs the pass21/22 table (same instances as ../pass24_j222/val_counts.sh), at
# split 0, split 2 (weighted), and split 2 --labeled (no class symmetry).
cd "$(dirname "$0")"
while read n p ea q eb r ec exp; do
  c0=$(./cover.exe $n $p $ea $q $eb $r $ec --split 0 --count 2>/dev/null | grep WEIGHTED | awk '{print $NF}')
  c2=$(./cover.exe $n $p $ea $q $eb $r $ec --split 2 --count 2>/dev/null | grep WEIGHTED | awk '{print $NF}')
  cl=$(./cover.exe $n $p $ea $q $eb $r $ec --split 2 --count --labeled 2>/dev/null | grep WEIGHTED | awk '{print $NF}')
  st=OK; [ "$c0" = "$exp" ] && [ "$c2" = "$exp" ] && [ "$cl" = "$exp" ] || st=MISMATCH
  echo "$n $p:$ea $q:$eb $r:$ec expected=$exp split0=$c0 split2=$c2 split2_labeled=$cl $st"
done <<EOT
6 2 2 3 2 1 1 30
6 2 3 3 2 1 1 46
6 2 2 3 3 1 1 66
6 2 1 3 2 1 1 22
6 2 2 3 1 1 1 18
6 2 3 3 3 1 1 82
6 2 1 3 1 1 1 10
10 2 2 5 2 1 1 28
10 2 3 5 2 1 1 44
10 2 1 5 2 1 1 20
10 2 1 5 1 1 1 20
14 2 1 7 1 1 1 624
14 2 2 7 1 1 1 1368
14 2 1 7 2 1 1 624
15 3 1 5 1 1 1 416
15 3 2 5 1 1 1 896
15 3 1 5 2 1 1 736
21 3 1 7 1 1 1 9792
21 3 2 7 1 1 1 13248
21 3 1 7 2 1 1 9792
30 2 1 3 1 5 1 105216
30 2 2 3 1 5 1 183168
30 2 2 3 2 5 2 344448
EOT
