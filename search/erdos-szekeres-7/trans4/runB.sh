#!/bin/bash
cd /c/w/explorer/search/erdos-szekeres-7/trans4
N=$1; TO=$2
for keep in 1,2 1,3 1,4 1,5 1,6 2,3 2,4 2,5 2,6 3,4 3,5 3,6 4,5 4,6 5,6; do
  timeout $TO python gen.py $N 6 $keep 0 w/m6_N${N}_k${keep/,/}.json > w/m6_N${N}_k${keep/,/}.log 2>&1 &
done
wait
