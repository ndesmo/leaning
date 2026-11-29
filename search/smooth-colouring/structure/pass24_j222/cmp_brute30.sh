#!/bin/sh
# Validation 2: per-task (J_{2,2,2}) counts at n=30 (Z4 x Z9 x Z25): j3dfs (out/cnt30_222.txt,
# from: j3dfs.exe 30 2 2 3 2 5 2 --split 2 --alllarge --count --ckpt out/cnt30_222.txt) vs brute_j3.py
cd "$(dirname "$0")"
for t in "$@"; do
  line=$(awk -v t=$t '$2==t' out/cnt30_222.txt); g2=$(echo $line | awk '{print $3}'); g3=$(echo $line | awk '{print $4}'); c=$(echo $line | awk '{print $7}')
  b=$(timeout 1500 python brute_j3.py 30 2:2 3:2 5:2 --fix2 $g2 --fix3 $g3 | sed 's/.*COUNT=\([0-9]*\).*failures among packings: \([0-9]*\).*/\1 fail=\2/')
  echo "task $t psi2=$g2 psi3=$g3 j3dfs=$c brute=$b"
done
