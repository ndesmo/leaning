#!/bin/sh
# Validation 1: jdfs --alllarge --count vs the brute_j.py / jsat.py counts of pass21 (README sec. 3 table),
# both without symmetry (split 0) and with the jsat task split (split 2, weighted sum).
cd "$(dirname "$0")"
while read n p ea q eb exp; do
  c0=$(./jdfs.exe $n $p $ea $q $eb 1 --split 0 --alllarge --count | grep WEIGHTED | awk '{print $NF}')
  c2=$(./jdfs.exe $n $p $ea $q $eb 1 --split 2 --alllarge --count | grep WEIGHTED | awk '{print $NF}')
  st=OK; [ "$c0" = "$exp" ] && [ "$c2" = "$exp" ] || st=MISMATCH
  echo "$n $p:$ea $q:$eb brute/jsat=$exp jdfs_split0=$c0 jdfs_split2=$c2 $st"
done <<EOT
6 2 2 3 2 30
6 2 3 3 2 46
6 2 2 3 3 66
6 2 1 3 2 22
6 2 2 3 1 18
6 2 3 3 3 82
6 2 1 3 1 10
10 2 2 5 2 28
10 2 3 5 2 44
10 2 1 5 2 20
10 2 1 5 1 20
14 2 1 7 1 624
14 2 2 7 1 1368
14 2 1 7 2 624
15 3 1 5 1 416
15 3 2 5 1 896
15 3 1 5 2 736
21 3 1 7 1 9792
21 3 2 7 1 13248
21 3 1 7 2 9792
EOT
