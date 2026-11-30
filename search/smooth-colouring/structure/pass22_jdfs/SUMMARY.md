# Pruned outputs

The n = 30 and n = 105 positive-control run directories `out/f105_*/` and `out/v30_*/` were packed
into `out/controls_n30_n105.tar.gz` and removed (issue #180). The n = 195 checkpoints
`out/n195_*/ck.txt` and `out/neg195_111/ck.txt` that `audit_jalpha.py` reads, and all of `logs/`,
are kept. The kept logs record these runs: `logs/f105_*.log` (in `outputs.tar.gz`) (every task line),
`logs/witness_checks_all.log` (790 PASS; read by `audit_jalpha.py`), `logs/val_counts.log`. Totals:
n = 30, five alpha, 10834 tasks, 322 SAT; n = 105, four alpha, 66020 tasks, 4 x 117 SAT;
322 + 468 = 790 witnesses.

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

### `out/f105_32537/`

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/f105_32537` (118 files, 1935794 bytes).
- What was searched: jdfs at n = 105, (P, EA, Q, EB, R) = (3,2,5,3,7), split 2: a positive control over every task.
- Result: 28611 tasks, all done: 117 SAT, 28494 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 105 3 2 5 3 7 --split 2 --ckpt out/f105_32537/ck.txt --witdir out/f105_32537
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `1a978691a3bae9fe9e825bbba5653f541029aedab4744f6ced4a1c02e3c82828`.

### `out/f105_32725/`

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/f105_32725` (118 files, 538646 bytes).
- What was searched: jdfs at n = 105, (P, EA, Q, EB, R) = (3,2,7,2,5), split 2: a positive control over every task.
- Result: 7735 tasks, all done: 117 SAT, 7618 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 105 3 2 7 2 5 --split 2 --ckpt out/f105_32725/ck.txt --witdir out/f105_32725
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `8249110b8283f34c8b466e0bd2ce02648bd043ba7add2fc09b3c99f366415cea`.

### `out/f105_33527/`

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/f105_33527` (118 files, 1198272 bytes).
- What was searched: jdfs at n = 105, (P, EA, Q, EB, R) = (3,3,5,2,7), split 2: a positive control over every task.
- Result: 17649 tasks, all done: 117 SAT, 17532 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 105 3 3 5 2 7 --split 2 --ckpt out/f105_33527/ck.txt --witdir out/f105_33527
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `c34b462648080e7a63a309f4e5057a86a9b7b37ec3c9b829f6d5f6a70b8af2c4`.

### `out/f105_52723/`

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/f105_52723` (118 files, 828456 bytes).
- What was searched: jdfs at n = 105, (P, EA, Q, EB, R) = (5,2,7,2,3), split 2: a positive control over every task.
- Result: 12025 tasks, all done: 117 SAT, 11908 UNSAT. One `ck.txt` plus 117 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 105 5 2 7 2 3 --split 2 --ckpt out/f105_52723/ck.txt --witdir out/f105_52723
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `0957c472269a2ce28c3f4d4362677752a82cd31e23eb15404436d677ad064df7`.

### `out/v30_21315/` (alpha = (1,1,1))

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/v30_21315` (41 files, 13491 bytes).
- What was searched: jdfs at n = 30, (P, EA, Q, EB, R) = (2,1,3,1,5), split 2: a positive control over every task.
- Result: 140 tasks, all done: 40 SAT, 100 UNSAT. One `ck.txt` plus 40 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 30 2 1 3 1 5 --split 2 --ckpt out/v30_21315/ck.txt --witdir out/v30_21315
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `15a644d0c987061aa037bb104b2dac7663e6829413b2f73a8fc554badab9ce17`.

### `out/v30_22335/` (alpha = (2,3,1))

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/v30_22335` (87 files, 246629 bytes).
- What was searched: jdfs at n = 30, (P, EA, Q, EB, R) = (2,2,3,3,5), split 2: a positive control over every task.
- Result: 3710 tasks, all done: 86 SAT, 3624 UNSAT. One `ck.txt` plus 86 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 30 2 2 3 3 5 --split 2 --ckpt out/v30_22335/ck.txt --witdir out/v30_22335
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `96f3c4f29d507f3951c218b94c99a5a149d7ee37a967925b64e2bd67505211f3`.

### `out/v30_22523/` (alpha = (2,1,2))

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/v30_22523` (55 files, 123310 bytes).
- What was searched: jdfs at n = 30, (P, EA, Q, EB, R) = (2,2,5,2,3), split 2: a positive control over every task.
- Result: 1850 tasks, all done: 54 SAT, 1796 UNSAT. One `ck.txt` plus 54 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 30 2 2 5 2 3 --split 2 --ckpt out/v30_22523/ck.txt --witdir out/v30_22523
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `de868257f29beee5c12d0aacb540bcb6f8f7b829d626d240a4da7f0682145288`.

### `out/v30_23325/` (alpha = (3,2,1))

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/v30_23325` (85 files, 174229 bytes).
- What was searched: jdfs at n = 30, (P, EA, Q, EB, R) = (2,3,3,2,5), split 2: a positive control over every task.
- Result: 2618 tasks, all done: 84 SAT, 2534 UNSAT. One `ck.txt` plus 84 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 30 2 3 3 2 5 --split 2 --ckpt out/v30_23325/ck.txt --witdir out/v30_23325
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `014f7799042402ff6e815fe5a1eeb9942a1ddc034569315592f4ab3c8af8385c`.

### `out/v30_32522/` (alpha = (1,2,2))

- Removed: `search/smooth-colouring/structure/pass22_jdfs/out/v30_32522` (59 files, 167580 bytes).
- What was searched: jdfs at n = 30, (P, EA, Q, EB, R) = (3,2,5,2,2), split 2: a positive control over every task.
- Result: 2516 tasks, all done: 58 SAT, 2458 UNSAT. One `ck.txt` plus 58 `wit_task_<id>.txt` witnesses.
- Rerun:

```
# from structure/pass22_jdfs/ (reconstructed from the directory name and the log header)
./jdfs.exe 30 3 2 5 2 2 --split 2 --ckpt out/v30_32522/ck.txt --witdir out/v30_32522
```

- Archive: `search/smooth-colouring/structure/pass22_jdfs/out/controls_n30_n105.tar.gz` (SHA-256 of the archive `be42b6400ba18e2ac8bf1aeacad4771f01633a2755133315353417f17b13f983`).
- SHA-256 of the removed set (recipe at the end): `56904dbb99fa3bc11275cf7ad137887e70b8b410a49368cb2dee3c4e6d7d5fdb`.
- The one archive holds all nine directories (799 files). `./checkall.sh` needs them unpacked.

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

- Removed: 47 files (15938786 bytes) under `search/smooth-colouring/structure/pass22_jdfs/`: `logs/` (42 files), `out/` (5 files).
- Kept as plain files in those folders: `logs/n195_122_run3.log`, `logs/n195_122_run4.log`, `logs/n195_212_run3.log`, `logs/n195_212_run4.log`, `logs/n195_231_run3.log`, `logs/n195_231_run4.log`, `logs/n195_321_run3.log`, `logs/n195_321_run4.log`, `logs/val_counts.log`, `out/n195_122/ck.txt`, `out/n195_212/ck.txt`, `out/n195_231/ck.txt`, `out/n195_321/ck.txt`, `out/neg195_111/ck.txt` (read by the audits, code, or short summaries) and 13 witness or witness-check files `wit*`.
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass22_jdfs/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass22_jdfs/outputs.tar.gz` (47 files; SHA-256 of the archive `378373ace39c5d1dafe7d6926dcf870ce1ac579cd5948d0b22921a5e48aad4a5`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `c4d2f1822dabdd6b22f394a9a37bacb954513b51c90be124114191f772ef8731`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass22_jdfs/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass22_jdfs/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass22_jdfs/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
