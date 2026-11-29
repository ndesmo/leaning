#!/bin/sh
# Progress / comparison summary of the pass-23 runs (read-only on pass22 files).
cd "$(dirname "$0")"
echo "== n=30 per-task (all split-2 tasks, vs jdfs v30 ck)"; cat logs/cmp_v30.log
echo "== n=30 witnesses: PASS $(grep -c PASS logs/witcheck_v30.log) FAIL $(grep -c FAIL logs/witcheck_v30.log)"
echo "== n=105 controls"; for x in 32537 32725 33527 52723; do [ -f out/c105/res_$x.txt ] && python compare.py out/c105/tasks_$x.txt out/c105/res_$x.txt; done
echo "== n=195 UNSAT sample (jdfs UNSAT tasks)"
for x in 321 231 212 122; do
  cat out/n195/unsat_$x.txt out/n195/unsat2_$x.txt | awk '!s[$1]++' > out/n195/allunsat_$x.txt
  python compare.py out/n195/allunsat_$x.txt out/n195/res_unsat_$x.txt
  awk 'NR==FNR{nd[$1]=$5;next} $5=="UNSAT"{c++; if(nd[$2]>0)h++; if(nd[$2]>=1000)k++} END{print "   jcnf-UNSAT tasks:",c+0,"; of these with jdfs nodes>0:",h+0,", nodes>=1000:",k+0}' out/n195/allunsat_$x.txt out/n195/res_unsat_$x.txt
done
echo "== n=195 jdfs-TIMEOUT tasks"
for x in 321 231 212 122; do echo "-- $x: $(wc -l < out/n195/timeout_$x.txt) tasks listed"; [ -f out/n195/res_timeout_$x.txt ] && cat out/n195/res_timeout_$x.txt; done
ls out/n195/wit_* 2>/dev/null && echo "!!! SAT WITNESS PRESENT: run check_j.py on it"
