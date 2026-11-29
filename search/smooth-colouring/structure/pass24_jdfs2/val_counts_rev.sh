#!/bin/sh
# Same as val_counts.sh but with the fully REVERSED prime branching order (2,3, then decreasing).
# Validation 1: jdfs2 --count (every prime a variable) vs brute_j.py counts (pass21 README sec. 3, pass22 sec. 3),
# without symmetry (split 0) and as the weighted sum over jdfs2's own task split (split 2).
cd "$(dirname "$0")"
while read n p ea q eb r exp; do
  c0=$(./jdfs2b.exe $n $p $ea $q $eb $r --order 199,197,193,191,181,179,173,167,163,157,151,149,139,137,131,127,113,109,107,103,101,97,89,83,79,73,71,67,61,59,53,47,43,41,37,31,29,23,19,17,13,11,7,5 --split 0 --count 2>/dev/null | grep WEIGHTED | awk '{print $NF}')
  c2=$(./jdfs2b.exe $n $p $ea $q $eb $r --order 199,197,193,191,181,179,173,167,163,157,151,149,139,137,131,127,113,109,107,103,101,97,89,83,79,73,71,67,61,59,53,47,43,41,37,31,29,23,19,17,13,11,7,5 --split 2 --count --threads 4 2>/dev/null | grep WEIGHTED | awk '{print $NF}')
  st=OK; [ "$c0" = "$exp" ] && [ "$c2" = "$exp" ] || st=MISMATCH
  echo "$n $p:$ea $q:$eb r=$r brute=$exp jdfs2_split0=$c0 jdfs2_split2=$c2 $st"
done <<EOT
6 2 2 3 2 1 30
6 2 3 3 2 1 46
6 2 2 3 3 1 66
6 2 1 3 2 1 22
6 2 2 3 1 1 18
6 2 3 3 3 1 82
6 2 1 3 1 1 10
10 2 2 5 2 1 28
10 2 3 5 2 1 44
10 2 1 5 2 1 20
10 2 1 5 1 1 20
14 2 1 7 1 1 624
14 2 2 7 1 1 1368
14 2 1 7 2 1 624
15 3 1 5 1 1 416
15 3 2 5 1 1 896
15 3 1 5 2 1 736
21 3 1 7 1 1 9792
21 3 2 7 1 1 13248
21 3 1 7 2 1 9792
30 2 1 3 1 5 105216
30 2 2 3 1 5 183168
EOT
