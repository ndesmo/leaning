#!/bin/sh
# n = 195 driver: sweep 1 with a 30 s per-task limit, then sweep 2 (no limit) on whatever is not done.
# Resumable: tasks with a "done" line in out/n195/ck.txt are skipped.  Never run two copies at once.
cd "$(dirname "$0")"
T=${THREADS:-14}
./cover_run.exe 195 3 2 5 2 13 2 --split 2 --threads $T --tlimit 30 --ckpt out/n195/ck.txt --witdir out/n195 > logs/n195_sweep1.log 2>&1
./cover_run.exe 195 3 2 5 2 13 2 --split 2 --threads $T --tlimit 0 --ckpt out/n195/ck.txt --witdir out/n195 > logs/n195_sweep2.log 2>&1
echo finished >> logs/n195_sweep2.log
