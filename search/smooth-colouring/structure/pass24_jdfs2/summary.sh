#!/bin/sh
# n = 195 progress and task-by-task comparison with jdfs (pass22) for both jdfs2 runs.
cd "$(dirname "$0")"
A321="3 3 5 2 13"; A231="3 2 5 3 13"; A212="3 2 13 2 5"; A122="5 2 13 2 3"
for t in 321 231 212 122; do eval a=\$A$t
  for d in n195 o195; do f=out/${d}_$t/ck.txt; [ -f $f ] || continue
    echo "== $d alpha=$t ($a): $(grep -c ' done ' $f) done, $(grep -c 'done SAT' $f) SAT, $(grep -c TIMEOUT $f) TIMEOUT lines"
    python compare.py $f ../pass22_jdfs/out/n195_$t/ck.txt 195 $a | tail -2
  done
done
