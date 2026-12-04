# Pruned outputs

The n = 30 and n = 105 positive-control run directories `out/f105_*/` and `out/v30_*/` were packed
into `out/controls_n30_n105.tar.gz` and removed (issue #180). The n = 195 checkpoints
`out/n195_*/ck.txt` and `out/neg195_111/ck.txt` that `audit_jalpha.py` reads, and all of `logs/`,
were kept by that unit (a later unit removed some logs; see the last section). These logs record
these runs: `logs/f105_*.log` (every task line; no longer tracked, see the last section),
`logs/witness_checks_all.log` (790 PASS; read by `audit_jalpha.py`), `logs/val_counts.log`. Totals:
n = 30, five alpha, 10834 tasks, 322 SAT; n = 105, four alpha, 66020 tasks, 4 x 117 SAT;
322 + 468 = 790 witnesses.

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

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

## Removed without an archive (issue #180, fourth unit)

A further 29 logs were removed from git (issue #180) without an archive, because a tar.gz of
them would exceed 1 MB. They stay local: `.gitignore` lists them.

- Removed: 29 files (15073195 bytes) under `search/smooth-colouring/structure/pass22_jdfs/`, no archive:
  `logs/c105_32537.log`,
  `logs/c105_32725.log`,
  `logs/c105_33527.log`,
  `logs/c105_52723.log`,
  `logs/f105_32537.log`,
  `logs/f105_32725.log`,
  `logs/f105_33527.log`,
  `logs/f105_52723.log`,
  `logs/n195_122_run1.err`,
  `logs/n195_122_run1.log`,
  `logs/n195_122_run3.err`,
  `logs/n195_122_run4.err`,
  `logs/n195_212_run1.err`,
  `logs/n195_212_run1.log`,
  `logs/n195_212_run3.err`,
  `logs/n195_212_run4.err`,
  `logs/n195_231_run1.err`,
  `logs/n195_231_run1.log`,
  `logs/n195_231_run2.err`,
  `logs/n195_231_run2.log`,
  `logs/n195_231_run3.err`,
  `logs/n195_231_run4.err`,
  `logs/n195_321_run1.err`,
  `logs/n195_321_run1.log`,
  `logs/n195_321_run2.err`,
  `logs/n195_321_run2.log`,
  `logs/n195_321_run3.err`,
  `logs/n195_321_run4.err`,
  `logs/probe321.log`.
- Kept as plain files: code and scripts; `README.md`; everything `audit_jalpha.py` reads
  (`out/n195_<α>/ck.txt`, `out/neg195_111/ck.txt`, `logs/n195_<α>_run3.log`,
  `logs/n195_<α>_run4.log`, `logs/val_counts.log`, `logs/witness_checks_all.log`); the logs the
  README or J_ALPHA.md cite (`logs/brute30_*.log`, including the empty `brute30_115.log` of the
  unfinished third brute run, `logs/cmp_jsat_pertask.log`, `logs/cmp_jsat_n195.log`,
  `logs/witness_checks_controls.log`, `logs/neg195_111_run1.log`, `logs/pids_run*.txt`); the jsat
  reference logs `logs/jsat30_*.log` (the only tracked record of the jsat side of the n = 30
  comparison, since `out/jsat30_*` was never committed); `out/probe/ck321.txt`; the
  positive-control checkpoints and witnesses `out/c105_*/`; `out/controls_n30_n105.tar.gz`. (All of
  these except the audited files and the archive were packed later into `cited.tar.gz`, last section.)
- What was searched and the result:
  - `logs/f105_*.log` (4): console logs of the full n = 105 positive-control runs, whose
    checkpoints and witnesses are in `out/controls_n30_n105.tar.gz`. Final lines:
    `SAT 117 UNSAT/COUNT 28494` (32537, wall 121.3 s), `SAT 117 UNSAT/COUNT 7618` (32725, 1.1 s),
    `SAT 117 UNSAT/COUNT 17532` (33527, 2.1 s), `SAT 117 UNSAT/COUNT 11908` (52723, 27.3 s), all
    `TIMEOUT 0`. The README marks this remark "not used".
  - `logs/c105_*.log` (4): console logs of the first-SAT positive controls; their checkpoints and
    witnesses `out/c105_*/` are kept (now in `cited.tar.gz`).
  - `logs/n195_<α>_run1.log`, `logs/n195_<α>_run2.log` (6): console logs of the first n = 195
    sweeps (killed, so no SUMMARY line). Every finished task is in `out/n195_<α>/ck.txt` (kept,
    read by the audit).
  - `logs/*.err` (14): all empty.
  - `logs/probe321.log`: console log of a 3000-task probe of α = (3,2,1) at n = 195 (1658 tasks
    done, all UNSAT, when it stopped). Its checkpoint `out/probe/ck321.txt` is kept (now in `cited.tar.gz`), because
    `logs/cmp_jsat_pertask.log` compares it with jsat.
- Rerun (from this directory; build as in README §2): the f105 runs with the commands in the
  sections above, stdout to `logs/f105_<tag>.log`; the n = 195 runs with
  `.\run195.ps1` (README §5), which resumes from the kept checkpoints. On a fresh checkpoint the
  n = 195 sweeps took many hours on a loaded machine, and none of these logs is byte-reproducible
  (thread order, `--tlimit` timeouts, times). The probe command was not recorded.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `18daae089faabc7214a73cb41a3ef6d10c20ed801769102451aa2a65bfa07632`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

### How the hash of this removed set was computed

The removed set is hashed from the committed blobs at commit `e9903d0a` (the last commit that holds the
files), so the result does not depend on `core.autocrlf`. Put the paths listed under "Removed" (with
the prefix `search/smooth-colouring/structure/<folder>/`) one per line in `list.txt`, then from the
repository root, in Git Bash:

```
C=e9903d0a
LC_ALL=C sort list.txt | while IFS= read -r f; do
  echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done | sha256sum
```

Each line hashed is `<sha256 of the file>  <repository-relative path>`, sorted bytewise by path.
No archive was made: a tar.gz of these files would exceed the 1 MB per-file limit of
`tools/check_bulk.py`. The files are in the git history; restore them with
`git checkout e9903d0a -- <path>`.

## `cited.tar.gz` (issue #180, packing unit: files earlier units left loose)

- Removed: 30 files (1048902 bytes) under `search/smooth-colouring/structure/pass22_jdfs/`:
  `logs/brute30_111.log`,
  `logs/brute30_115.log`,
  `logs/brute30_211.log`,
  `logs/cmp_jsat_n195.log`,
  `logs/cmp_jsat_pertask.log`,
  `logs/jsat30_21315.log`,
  `logs/jsat30_22335.log`,
  `logs/jsat30_22523.log`,
  `logs/jsat30_23325.log`,
  `logs/jsat30_32522.log`,
  `logs/neg195_111_run1.log`,
  `logs/pids_run1.txt`,
  `logs/pids_run2.txt`,
  `logs/witness_checks_controls.log`,
  `out/c105_32537/ck.txt`,
  `out/c105_32537/wit_task_45.txt`,
  `out/c105_32537/wit_task_46.txt`,
  `out/c105_32537/wit_task_47.txt`,
  `out/c105_32537/wit_task_48.txt`,
  `out/c105_32725/ck.txt`,
  `out/c105_32725/wit_task_1093.txt`,
  `out/c105_33527/ck.txt`,
  `out/c105_33527/wit_task_38.txt`,
  `out/c105_33527/wit_task_39.txt`,
  `out/c105_33527/wit_task_40.txt`,
  `out/c105_33527/wit_task_41.txt`,
  `out/c105_52723/ck.txt`,
  `out/c105_52723/wit_task_832.txt`,
  `out/c105_52723/wit_task_833.txt`,
  `out/probe/ck321.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; everything `audit_jalpha.py` reads (`out/n195_<α>/ck.txt`, `out/neg195_111/ck.txt`, `logs/n195_<α>_run3.log`, `logs/n195_<α>_run4.log`, `logs/val_counts.log`, `logs/witness_checks_all.log`), and the earlier archive `out/controls_n30_n105.tar.gz`.
- What was searched and the result (README §3 and §5; the earlier sections of this file):
  - `logs/brute30_111.log` (`COUNT=105216`), `logs/brute30_211.log` (`COUNT=183168`): the
    three-prime n = 30 brute-force counts of README §3.1; `logs/brute30_115.log` is the empty log
    of the unfinished third brute run.
  - `logs/cmp_jsat_pertask.log`, `logs/cmp_jsat_n195.log`: the per-task comparison with jsat of
    README §3.2 (0 disagreements).
  - `logs/jsat30_21315.log`, `logs/jsat30_22335.log`, `logs/jsat30_22523.log`,
    `logs/jsat30_23325.log`, `logs/jsat30_32522.log`: the jsat reference runs at n = 30, the jsat
    side of that comparison (final lines: tasks 140, 3710, 1850, 2618, 2516; SAT 40, 86, 54, 84, 58).
  - `logs/witness_checks_controls.log`: the control witnesses checked with
    `../pass21_jalpha/check_j.py`, X = 5000 (README §3.3).
  - `logs/neg195_111_run1.log`: the (1,1,1) negative control at n = 195, final line
    `SUMMARY: tasks this run SAT 0 UNSAT/COUNT 525 TIMEOUT 0 wall 1.3s` (README §3.4).
  - `logs/pids_run1.txt`, `logs/pids_run2.txt`: the PIDs of the n = 195 runs (README §5).
  - `out/c105_32537/`, `out/c105_32725/`, `out/c105_33527/`, `out/c105_52723/` (15 files: four
    `ck.txt` and 11 `wit_task_<id>.txt`): checkpoints and witnesses of the n = 105 first-SAT
    positive controls (README §3.3).
  - `out/probe/ck321.txt`: checkpoint of a 3000-task probe of α = (3,2,1) at n = 195 (1658 tasks
    done, all UNSAT, when it stopped), which `logs/cmp_jsat_pertask.log` compares with jsat.
- Rerun (from this directory; build as in README §2): `jsat_v30.sh` (jsat reference runs),
  `cmp_jsat.py` (comparisons), `./checkall.sh` (witness checks), `.\run195.ps1` (n = 195, README
  §5). The exact brute-force, n = 105 control, negative-control and probe command lines were not
  recorded; the logs are not byte-reproducible (thread order, times).
- Archive: `search/smooth-colouring/structure/pass22_jdfs/cited.tar.gz` (30 files, 123728 bytes; SHA-256 of the archive `b8e153b87da2d679a2e82136c041c68e4d40cf841573d3619fcda374033c86a7`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass22_jdfs/logs/brute30_111.log`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `4140b9878e934fd94a856bf6d2a336761b31439d0bc34b5f7afe6b54faaada5f`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass22_jdfs/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass22_jdfs/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass22_jdfs/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
