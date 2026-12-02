T=1200
for cfg in "1 0 0" "1 12 0" "0 0 1" ; do
 python run2.py 26 7 5 6 $T $cfg > logs/p2_m756_26_${cfg// /_}.log 2>&1 &
 python run2.py 27 7 5 7 $T $cfg > logs/p2_m757_27_${cfg// /_}.log 2>&1 &
done
wait
