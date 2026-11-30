#!/bin/sh
# Run all 30 Z225 cubes (s1, s2 x 15), 4 in parallel, 1200 s timeout each. Logs in out/.
cd "$(dirname "$0")"
for cs in s1 s2; do for i in $(seq 0 14); do echo "$cs $i"; done; done | \
  xargs -P ${JOBS:-4} -n 2 sh -c 'timeout 1200 python z225cube.py 225 $0 $1 > out/$0_$1.out 2>&1; echo "exit $?" >> out/$0_$1.out'
