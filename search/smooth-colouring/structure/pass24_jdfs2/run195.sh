#!/bin/sh
export PATH="/usr/bin:/bin:$PATH"   # needed when started via Start-Process (non-login sh)
# n = 195 driver: (1) the hardest jdfs tasks (all TIMEOUT keys + top 300 by jdfs nodes) for all four alpha,
# then (2) full sweeps. Resumable: tasks already 'done' in out/n195_<a>/ck.txt are skipped.
cd "$(dirname "$0")"
T=${1:-10}
A321="3 3 5 2 13"; A231="3 2 5 3 13"; A212="3 2 13 2 5"; A122="5 2 13 2 3"
for t in 321 231 212 122; do eval a=\$A$t; mkdir -p out/n195_$t
  ./jdfs2.exe 195 $a --threads $T --keys out/hard_$t.txt --ckpt out/n195_$t/ck.txt --witdir out/n195_$t > logs/n195_${t}_hard.log 2>&1
done
for t in 212 122 321 231; do eval a=\$A$t
  ./jdfs2.exe 195 $a --threads $T --ckpt out/n195_$t/ck.txt --witdir out/n195_$t > logs/n195_${t}_full.log 2>&1
done
echo ALLDONE > logs/n195_driver.done
