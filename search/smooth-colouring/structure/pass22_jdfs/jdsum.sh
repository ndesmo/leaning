#!/bin/sh
# progress of the n = 195 jdfs runs: done / total, SAT, pending TIMEOUT lines, sum of task times
cd "$(dirname "$0")"
for t in 321:29415 231:47685 212:23443 122:36445; do a=${t%%:*}; tot=${t##*:}; f=out/n195_$a/ck.txt
  awk -v a=$a -v tot=$tot '/ done /{d[$2]=1; s+=$10; if ($6=="SAT") sat++} /TIMEOUT/{to[$2]=1}
    END {nd=length(d); nt=0; for (i in to) if (!(i in d)) nt++;
         printf "alpha %s: done %d / %d (%.2f%%), SAT %d, timed-out pending %d, sum task time %.0fs\n", a, nd, tot, 100*nd/tot, sat+0, nt, s}' $f
done
