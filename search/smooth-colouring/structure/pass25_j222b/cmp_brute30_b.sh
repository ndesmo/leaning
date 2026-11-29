#!/bin/sh
# cover.exe per-task counts at n = 30 (out/cnt30.txt) vs the black-box ../pass24_j222/brute_j3.py,
# on every task with nonzero count plus 100 random zero tasks. 4 in parallel, 300 s cap per task.
cd "$(dirname "$0")"
{ awk '$7!=0{print $2,$3,$4,$7}' out/cnt30.txt; awk '$7==0{print $2,$3,$4,$7}' out/cnt30.txt | python -c "import sys,random;random.seed(7);L=sys.stdin.readlines();sys.stdout.write(''.join(random.sample(L,100)))" | tr -d '\015'; } |
while read id a b c; do echo "$id $a $b $c"; done | xargs -P 4 -L 1 sh -c 'r=$(timeout 300 python ../pass24_j222/brute_j3.py 30 2:2 3:2 5:2 --fix2 $1 --fix3 $2 2>&1 | sed -n "s/.*COUNT=\([0-9]*\).*failures among packings: \([0-9]*\).*/\1 fail=\2/p"); set -- $0 $1 $2 $3 $r; st=MISMATCH; [ "$4" = "$5" ] && st=OK; echo "task $1 fix2=$2 fix3=$3 cover=$4 brute=$5 $6 $st"' > logs/cmp_brute30_b.log
echo "OK $(grep -c ' OK$' logs/cmp_brute30_b.log) MISMATCH $(grep -c MISMATCH logs/cmp_brute30_b.log)" >> logs/cmp_brute30_b.log
