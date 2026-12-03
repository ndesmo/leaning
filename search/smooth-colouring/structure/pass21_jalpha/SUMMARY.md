# Pruned outputs

The per-task checkpoints `task_<id>.txt` of the three n = 105 split-2 positive controls were packed
into `out/c105_s2_tasks.tar.gz` and removed (issue #180). The cited witnesses
`out/c105_231s2/wit_task_46.txt`, `out/c105_212s2/wit_task_1093.txt`,
`out/c105_122s2/wit_task_833.txt` and the `timeout_*.txt` files stay as plain files (the three
witnesses were packed later into `cited.tar.gz`, last section). pass22_jdfs
compared jdfs against exactly these jsat tasks (46 + 1094 + 833;
`../pass22_jdfs/logs/cmp_jsat_pertask.log`, kept; now in `../pass22_jdfs/cited.tar.gz`).

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

### `out/c105_231s2/task_*.txt` (alpha = (2,3,1))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_231s2` with grep filter `/task_\d+\.txt$` (46 files, 4214 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 46 task files: 45 UNSAT, 1 SAT (task 46, `wit_task_46.txt`, kept; now in `cited.tar.gz`).
- Rerun:

```
JSAT_TLIMIT=60 python jsat.py 105 3 2 5 3 7 --split 2 --first --solver glucose4 --outdir out/c105_231s2
```

- Archive: `search/smooth-colouring/structure/pass21_jalpha/out/c105_s2_tasks.tar.gz` (SHA-256 of the archive `67fc5cf79625e8678b2c8434bc6790a9498db7e2a309d27bb36d76f231f9fc5b`).
- SHA-256 of the removed set (recipe at the end): `f1d51e0be222351d2927f1c0f956637a60fa74b0f57bc3e92baa1e0b65298e72`.

### `out/c105_212s2/task_*.txt` (alpha = (2,1,2))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_212s2` with grep filter `/task_\d+\.txt$` (1094 files, 88056 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 1094 task files: 1093 UNSAT, 1 SAT (task 1093, `wit_task_1093.txt`, kept; now in `cited.tar.gz`).
- Rerun:

```
JSAT_TLIMIT=60 python jsat.py 105 3 2 7 2 5 --split 2 --first --solver glucose4 --outdir out/c105_212s2
```

- Archive: `search/smooth-colouring/structure/pass21_jalpha/out/c105_s2_tasks.tar.gz` (SHA-256 of the archive `67fc5cf79625e8678b2c8434bc6790a9498db7e2a309d27bb36d76f231f9fc5b`).
- SHA-256 of the removed set (recipe at the end): `db0df67a058bf65bf4b6e938886122ba7bcbf87d1a6d45f1adb1f0dfe9f08c7e`.

### `out/c105_122s2/task_*.txt` (alpha = (1,2,2))

- Removed: `search/smooth-colouring/structure/pass21_jalpha/out/c105_122s2` with grep filter `/task_\d+\.txt$` (833 files, 66832 bytes).
- What was searched: jsat n = 105, `--split 2 --first`, 60 s per task.
- Result: 833 task files: 832 UNSAT, 1 SAT (task 833, `wit_task_833.txt`, kept; now in `cited.tar.gz`).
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

### `outputs.tar.gz` (logs and outputs)

- Removed: 66 files (635867 bytes) under `search/smooth-colouring/structure/pass21_jalpha/`: `logs/` (18 files), `out/` (48 files).
- Kept as plain files in those folders: `logs/n195_summary_pass21.txt` (read by the audits, code, or short summaries) and 10 witness or witness-check files `wit*` (packed later into `cited.tar.gz`, last section).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass21_jalpha/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass21_jalpha/outputs.tar.gz` (66 files; SHA-256 of the archive `18cc3ec2c353b4f95890028662891a561aba62d23e40f0aa6abf471544872160`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `ecfabbd1ba1ebf8bd24fadffe3192d9951c947fe528f717e3ec3db310c1cc7b2`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass21_jalpha/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass21_jalpha/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass21_jalpha/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

## `cited.tar.gz` (issue #180, packing unit: files earlier units left loose)

- Removed: 12 files (3628 bytes) under `search/smooth-colouring/structure/pass21_jalpha/`:
  `logs/witness_checks.log`,
  `out/c105_122s2/wit_task_833.txt`,
  `out/c105_212s2/wit_task_1093.txt`,
  `out/c105_231s2/wit_task_46.txt`,
  `out/c105_321/wit_task_1.txt`,
  `out/c30_122/wit_task_4.txt`,
  `out/c30_212/wit_task_4.txt`,
  `out/c30_231/wit_task_1.txt`,
  `out/c30_321/wit_task_1.txt`,
  `out/t30_321/wit_task_1.txt`,
  `wit/bad2_c105_321.txt`,
  `wit/bad_c105_321.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; `logs/n195_summary_pass21.txt` (a short summary), and the earlier archives `out/c105_s2_tasks.tar.gz` and `outputs.tar.gz`. No audit reads the packed files.
- What was searched and the result (README, "Positive controls" and "Checker negative control"):
  - the eight jsat positive-control witnesses of the README table: `out/c30_321/wit_task_1.txt`,
    `out/c30_231/wit_task_1.txt`, `out/c30_212/wit_task_4.txt`, `out/c30_122/wit_task_4.txt`,
    `out/c105_321/wit_task_1.txt`, `out/c105_231s2/wit_task_46.txt`,
    `out/c105_212s2/wit_task_1093.txt`, `out/c105_122s2/wit_task_833.txt`. Every one passes
    `check_j.py` with X = 5000 (`logs/witness_checks.log`: one PASS line each).
  - `wit/bad_c105_321.txt` (ψ(2) shifted) and `wit/bad2_c105_321.txt` (ψ(193) shifted), two
    corrupted copies of a valid witness; both are rejected (`logs/witness_checks.log`: FAIL).
  - `out/t30_321/wit_task_1.txt`: a further n = 30 witness with the header `30 2 3 3 2 5` (the
    (3,2,1) configuration), different from `out/c30_321/wit_task_1.txt`. No text cites it and its
    command was not recorded.
- Rerun (from this directory): the commands in the README table "Positive controls"; then
  `python check_j.py <wit> 5000` on each witness (README). The loop that wrote
  `logs/witness_checks.log` was not recorded.
- Archive: `search/smooth-colouring/structure/pass21_jalpha/cited.tar.gz` (12 files, 1763 bytes; SHA-256 of the archive `dccb388961a49bd0900bbff084015404ebcb48a501b6fdb1734c080e4e199378`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass21_jalpha/logs/witness_checks.log`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `208e27da032bf63a83b278cb53115290ccc99bfa80db44ccb785a8e0320e0273`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass21_jalpha/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass21_jalpha/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass21_jalpha/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
