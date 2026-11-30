# Pruned outputs

The n = 30 and n = 105 positive-control run directories `out/f105_*/`, `out/v30_*/` and `out/o30_*/`
were packed into `out/controls_n30_n105.tar.gz` and removed (issue #180). Everything
`audit_jalpha.py` reads (`out/n195_*/ck.txt`, `out/o195_212/`, `out/neg195_111/ck.txt`,
`out/timeout_*.txt`, `logs/cmp_*.log`, `logs/witness_checks.log`, `logs/val_counts.log`) is kept.
The kept logs `logs/cmp_v30.log`, `logs/cmp_f105.log` and `logs/cmp_o30.log` give the task-by-task
comparison with jdfs (0 disagreements), and `logs/witness_checks.log` the 790 PASS.

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

### `out/f105_32537/`

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/f105_32537` (118 files, 1903383 bytes).
- What was searched: jdfs2 at n = 105, (P, EA, Q, EB, R) = (3,2,5,3,7), split 2: a positive control over every task.
- Result: 28611 tasks, all done: 117 SAT, 28494 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 105 3 2 5 3 7 --split 2 --ckpt out/f105_32537/ck.txt --witdir out/f105_32537
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `6847a69109684782b85d8ed72615b2b1b492cb85a96b11b511e9214f0e82878e`.

### `out/f105_32725/`

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/f105_32725` (118 files, 527180 bytes).
- What was searched: jdfs2 at n = 105, (P, EA, Q, EB, R) = (3,2,7,2,5), split 2: a positive control over every task.
- Result: 7735 tasks, all done: 117 SAT, 7618 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 105 3 2 7 2 5 --split 2 --ckpt out/f105_32725/ck.txt --witdir out/f105_32725
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `0062910bbeb01a7186688c08edbea4ae1cb0fc755e4657d789dc0a12bc86bcbd`.

### `out/f105_33527/`

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/f105_33527` (118 files, 1176844 bytes).
- What was searched: jdfs2 at n = 105, (P, EA, Q, EB, R) = (3,3,5,2,7), split 2: a positive control over every task.
- Result: 17649 tasks, all done: 117 SAT, 17532 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 105 3 3 5 2 7 --split 2 --ckpt out/f105_33527/ck.txt --witdir out/f105_33527
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `8bfa7f2a03c8d72bd112c8b25473cfbca45547a7c6749cb50c57ef792523d751`.

### `out/f105_52723/`

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/f105_52723` (118 files, 812633 bytes).
- What was searched: jdfs2 at n = 105, (P, EA, Q, EB, R) = (5,2,7,2,3), split 2: a positive control over every task.
- Result: 12025 tasks, all done: 117 SAT, 11908 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 105 5 2 7 2 3 --split 2 --ckpt out/f105_52723/ck.txt --witdir out/f105_52723
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `7585e3d64647a199c7262ed1a693b668e5bf5f4f90623a28ac6cec105dbc4e80`.

### `out/v30_21315/` (alpha = (1,1,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/v30_21315` (41 files, 12171 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,1,3,1,5), split 2: a positive control over every task.
- Result: 140 tasks, all done: 40 SAT, 100 UNSAT. One `ck.txt` plus 40 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 30 2 1 3 1 5 --split 2 --ckpt out/v30_21315/ck.txt --witdir out/v30_21315
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `21cca9ac9c7369f6d198a5712af72e5860f3b5d64fdcd365844c3afcd30013c6`.

### `out/v30_22335/` (alpha = (2,3,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/v30_22335` (87 files, 240282 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,2,3,3,5), split 2: a positive control over every task.
- Result: 3710 tasks, all done: 86 SAT, 3624 UNSAT. One `ck.txt` plus 86 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 30 2 2 3 3 5 --split 2 --ckpt out/v30_22335/ck.txt --witdir out/v30_22335
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `7e39c50071769718910c8956e8f8742940d1190352dedc4afecd401e78a110e0`.

### `out/v30_22523/` (alpha = (2,1,2))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/v30_22523` (55 files, 119796 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,2,5,2,3), split 2: a positive control over every task.
- Result: 1850 tasks, all done: 54 SAT, 1796 UNSAT. One `ck.txt` plus 54 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 30 2 2 5 2 3 --split 2 --ckpt out/v30_22523/ck.txt --witdir out/v30_22523
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `21061eabdbf8e64224c8a8974ffdbe55abf3fa25ec72290ee0df3d4961435e74`.

### `out/v30_23325/` (alpha = (3,2,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/v30_23325` (85 files, 169042 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,3,3,2,5), split 2: a positive control over every task.
- Result: 2618 tasks, all done: 84 SAT, 2534 UNSAT. One `ck.txt` plus 84 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 30 2 3 3 2 5 --split 2 --ckpt out/v30_23325/ck.txt --witdir out/v30_23325
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `405533313519d28123e4fd8caa8551aca5b492c2838f50569fbae227edd4636e`.

### `out/v30_32522/` (alpha = (1,2,2))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/v30_32522` (59 files, 163268 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (3,2,5,2,2), split 2: a positive control over every task.
- Result: 2516 tasks, all done: 58 SAT, 2458 UNSAT. One `ck.txt` plus 58 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2.exe 30 3 2 5 2 2 --split 2 --ckpt out/v30_32522/ck.txt --witdir out/v30_32522
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `193a119215e8cb7ad2d6fd6520c2b00b81b8909a9be127c5cc1df86586d292c4`.

### `out/o30_21315/` (alpha = (1,1,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/o30_21315` (41 files, 12209 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,1,3,1,5), split 2, order 13,11,7,5: a positive control over every task.
- Result: 140 tasks, all done: 40 SAT, 100 UNSAT. One `ck.txt` plus 40 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2b.exe 30 2 1 3 1 5 --split 2 --order 13,11,7,5 --ckpt out/o30_21315/ck.txt --witdir out/o30_21315
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `f3a48c432fcee1857410bba1e6d15b8fb8cdd3cfbfe0a4aae628f57e71ceafbf`.

### `out/o30_22335/` (alpha = (2,3,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/o30_22335` (87 files, 240410 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,2,3,3,5), split 2, order 13,11,7,5: a positive control over every task.
- Result: 3710 tasks, all done: 86 SAT, 3624 UNSAT. One `ck.txt` plus 86 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2b.exe 30 2 2 3 3 5 --split 2 --order 13,11,7,5 --ckpt out/o30_22335/ck.txt --witdir out/o30_22335
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `be835c61032c94b79b16ade109d8ee9300f4af34e8821c8cfa3b62f549973220`.

### `out/o30_22523/` (alpha = (2,1,2))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/o30_22523` (55 files, 119902 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,2,5,2,3), split 2, order 13,11,7,5: a positive control over every task.
- Result: 1850 tasks, all done: 54 SAT, 1796 UNSAT. One `ck.txt` plus 54 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2b.exe 30 2 2 5 2 3 --split 2 --order 13,11,7,5 --ckpt out/o30_22523/ck.txt --witdir out/o30_22523
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `58a6674b860908e78b7473b3b2fe5785713f1acc1ea0668d621da4c09500abf6`.

### `out/o30_23325/` (alpha = (3,2,1))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/o30_23325` (85 files, 169187 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (2,3,3,2,5), split 2, order 13,11,7,5: a positive control over every task.
- Result: 2618 tasks, all done: 84 SAT, 2534 UNSAT. One `ck.txt` plus 84 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2b.exe 30 2 3 3 2 5 --split 2 --order 13,11,7,5 --ckpt out/o30_23325/ck.txt --witdir out/o30_23325
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `1d9443d37d52b3b8b382a3d65403813da2dcbf5ca0a0198e559920446cc23722`.

### `out/o30_32522/` (alpha = (1,2,2))

- Removed: `search/smooth-colouring/structure/pass24_jdfs2/out/o30_32522` (59 files, 163383 bytes).
- What was searched: jdfs2 at n = 30, (P, EA, Q, EB, R) = (3,2,5,2,2), split 2, order 13,11,7,5: a positive control over every task.
- Result: 2516 tasks, all done: 58 SAT, 2458 UNSAT. One `ck.txt` plus 58 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass24_jdfs2/ (reconstructed from the directory name and the log header)
./jdfs2b.exe 30 3 2 5 2 2 --split 2 --order 13,11,7,5 --ckpt out/o30_32522/ck.txt --witdir out/o30_32522
```

- Archive: `search/smooth-colouring/structure/pass24_jdfs2/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `7126b3d747505fc110742e3bc5cbaf4ba523050351d2f3712efae92791bb6608`).
- SHA-256 of the removed set (recipe at the end): `dc99ae0caca66033f969c43c538266b59c85c2090ee9049f619e8a01ca233d08`.
- The one archive holds all fourteen directories (1126 files). `./checkwits.sh` needs them unpacked.

## How the hashes were computed

Each removed set is hashed from the committed blobs at commit `2e03b438` (the last commit that holds
the files), so the result does not depend on `core.autocrlf`. From the repository root, in Git Bash:

```
C=2e03b438
git ls-tree -r --name-only $C -- <path> [| grep -E '<filter>'] | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

Each archive was made with
`git -c core.autocrlf=false archive --format=tar.gz -o <archive> 2e03b438 -- <path>` and holds the
removed files byte for byte. Unpack it from the repository root with `tar xzf <archive>`: the paths
inside are repository-relative, so the files return to their old places. The files are also in the
git history (`git checkout 2e03b438 -- <path>`).

### `outputs.tar.gz` (logs and outputs)

- Removed: 29 files (5013755 bytes) under `search/smooth-colouring/structure/pass24_jdfs2/`: `logs/` (21 files), `out/` (8 files).
- Kept as plain files in those folders: `logs/cmp_f105.log`, `logs/cmp_o30.log`, `logs/cmp_v30.log`, `logs/val_counts.log`, `out/n195_122/ck.txt`, `out/n195_212/ck.txt`, `out/n195_231/ck.txt`, `out/n195_321/ck.txt`, `out/neg195_111/ck.txt`, `out/o195_212/ck.txt`, `out/timeout_122.txt`, `out/timeout_212.txt`, `out/timeout_231.txt`, `out/timeout_321.txt` (read by the audits, code, or short summaries) and 1 witness or witness-check files `wit*`.
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass24_jdfs2/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass24_jdfs2/outputs.tar.gz` (29 files; SHA-256 of the archive `85c8d1777dda6a334b5cfa4e27127246c9bb22bb3a8b801bad292f0b994f5f75`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `01130b4cc021b4fc54a08f08e30a76e79d97e9e09891d104639ac9cedc3e6de6`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass24_jdfs2/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass24_jdfs2/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass24_jdfs2/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
