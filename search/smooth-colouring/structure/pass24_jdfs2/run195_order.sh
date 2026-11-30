#!/bin/sh
export PATH="/usr/bin:/bin:$PATH"   # needed when started via Start-Process (non-login sh)
# Second, genuinely different search tree: fixed order 2,3,13,11,7,5,17,19,... (jdfs2b.exe = jdfs2.rs built after --order was added)
# on the jdfs TIMEOUT tasks of all four alpha. Separate checkpoints out/o195_<a>/ck.txt. Resumable.
cd "$(dirname "$0")"
T=${1:-2}
A321="3 3 5 2 13"; A231="3 2 5 3 13"; A212="3 2 13 2 5"; A122="5 2 13 2 3"
for t in 212 122 321 231; do eval a=\$A$t; mkdir -p out/o195_$t
  ./jdfs2b.exe 195 $a --order 13,11,7,5 --threads $T --keys out/timeout_$t.txt --ckpt out/o195_$t/ck.txt --witdir out/o195_$t > logs/o195_${t}.log 2>&1
done
echo ALLDONE > logs/o195_driver.done
