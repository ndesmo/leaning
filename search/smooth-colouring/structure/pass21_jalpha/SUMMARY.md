# Pruned outputs

The per-task checkpoints `task_<id>.txt` of the three n = 105 split-2 positive controls were packed
into `out/c105_s2_tasks.tar.gz` and removed (issue #180). The cited witnesses
`out/c105_231s2/wit_task_46.txt`, `out/c105_212s2/wit_task_1093.txt`,
`out/c105_122s2/wit_task_833.txt` and the `timeout_*.txt` files stay as plain files. pass22_jdfs
compared jdfs against exactly these jsat tasks (46 + 1094 + 833;
`../pass22_jdfs/logs/cmp_jsat_pertask.log`, kept).

### `out/c105_231s2/task_*.txt` (alpha = (2,3,1))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_231s2` with grep filter `/task_\d+\.txt$` (46 files, 4214 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 46 task files: 45 UNSAT, 1 SAT (task 46, `wit_task_46.txt`, kept).
- Rerun:

```
JSAT_TLIMIT=60 python jsat.py 105 3 2 5 3 7 --split 2 --first --solver glucose4 --outdir out/c105_231s2
```

- Archive: `search/smooth-colouring/structure/pass21_jalpha/out/c105_s2_tasks.tar.gz` (SHA-256 of the archive `67fc5cf79625e8678b2c8434bc6790a9498db7e2a309d27bb36d76f231f9fc5b`).
- SHA-256 of the removed set (recipe at the end): `f1d51e0be222351d2927f1c0f956637a60fa74b0f57bc3e92baa1e0b65298e72`.

### `out/c105_212s2/task_*.txt` (alpha = (2,1,2))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_212s2` with grep filter `/task_\d+\.txt$` (1094 files, 88056 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 1094 task files: 1093 UNSAT, 1 SAT (task 1093, `wit_task_1093.txt`, kept).
- Rerun:

```
JSAT_TLIMIT=60 python jsat.py 105 3 2 7 2 5 --split 2 --first --solver glucose4 --outdir out/c105_212s2
```

- Archive: `search/smooth-colouring/structure/pass21_jalpha/out/c105_s2_tasks.tar.gz` (SHA-256 of the archive `67fc5cf79625e8678b2c8434bc6790a9498db7e2a309d27bb36d76f231f9fc5b`).
- SHA-256 of the removed set (recipe at the end): `db0df67a058bf65bf4b6e938886122ba7bcbf87d1a6d45f1adb1f0dfe9f08c7e`.

### `out/c105_122s2/task_*.txt` (alpha = (1,2,2))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_122s2` with grep filter `/task_\d+\.txt$` (833 files, 66832 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 833 task files: 832 UNSAT, 1 SAT (task 833, `wit_task_833.txt`, kept).
- Rerun:

```
JSAT_TLIMIT=60 python jsat.py 105 5 2 7 2 3 --split 2 --first --solver glucose4 --outdir out/c105_122s2
```

- Archive: `search/smooth-colouring/structure/pass21_jalpha/out/c105_s2_tasks.tar.gz` (SHA-256 of the archive `67fc5cf79625e8678b2c8434bc6790a9498db7e2a309d27bb36d76f231f9fc5b`).
- SHA-256 of the removed set (recipe at the end): `5439df9ef3ef00b405e877406e7096a829c8e07124fcd264f727ca4c38da0d18`.
- The one archive holds all three task sets (1973 files).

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
