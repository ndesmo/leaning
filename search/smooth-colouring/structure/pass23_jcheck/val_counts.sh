#!/bin/sh
# Validation 1: jcnf.py count (model enumeration, all primes variables) vs brute_j.py/jsat/jdfs counts.
cd "$(dirname "$0")"
while read n p ea q eb r exp; do
  c=$(python jcnf.py $n $p $ea $q $eb $r count | awk '{for(i=1;i<=NF;i++) if($i ~ /^count=/) print substr($i,7)}')
  st=OK; [ "$c" = "$exp" ] || st=MISMATCH
  echo "$n $p:$ea $q:$eb r=$r expected=$exp jcnf=$c $st"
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
EOT
