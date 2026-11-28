#!/bin/sh
# pass 18: positive controls for gtile7 at hd=625 (p=5, level 3), the setting of the n=195 main run.
# For each n and each split i/20: run gtile7, and if EXISTS convert and check the witness
# (direct_check3.py = definition check, liftcheck3.py = is it a genuine level-3 witness).
# usage (from this directory): sh ctl_run.sh "25 40 45 50" 60
cd "$(dirname "$0")"; NS=${1:-"25 40 45 50"}; TO=${2:-60}
IND=../../../independent
for n in $NS; do for i in $(seq 0 19); do
  f=ctl_splits/n${n}_s$i.txt
  timeout $TO ../../gtile7.exe n=$n p=5 hd=625 mode=coset split=$i/20 > $f 2>/dev/null
  if grep -q "result=EXISTS" $f; then
    python $IND/g7tojson.py $n 5 3 $f ctl_splits/n${n}_s$i.json
    d=$(python $IND/direct_check3.py ctl_splits/n${n}_s$i.json | head -1)
    l=$(python $IND/liftcheck3.py ctl_splits/n${n}_s$i.json | grep -o "NOT_A_LIFT_strong=[A-Za-z]*" | head -1)
    echo "n=$n split=$i/20 EXISTS $d $l"
  else echo "n=$n split=$i/20 $(grep -o 'result=[A-Z]*' $f || echo 'no result (timeout '$TO's)')"; fi
done; done
