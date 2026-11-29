#!/bin/sh
# Validation 1: j3dfs --alllarge --count vs brute_j.py / jsat.py / jdfs counts (pass21 sec.3 table,
# pass22 n=30 rows), split 0 and split 2 (weighted).  Columns: n p ea q eb r ec expected
cd "$(dirname "$0")"
while read n p ea q eb r ec exp; do
  c0=$(./j3dfs.exe $n $p $ea $q $eb $r $ec --split 0 --alllarge --count | grep WEIGHTED | awk '{print $NF}')
  c2=$(./j3dfs.exe $n $p $ea $q $eb $r $ec --split 2 --alllarge --count | grep WEIGHTED | awk '{print $NF}')
  st=OK; [ "$c0" = "$exp" ] && [ "$c2" = "$exp" ] || st=MISMATCH
  echo "$n $p:$ea $q:$eb $r:$ec expected=$exp j3dfs_split0=$c0 j3dfs_split2=$c2 $st"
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
EOT
