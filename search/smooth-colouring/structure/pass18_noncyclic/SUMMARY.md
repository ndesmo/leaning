# Pruned outputs

The partial n = 195 checkpoints `out/n195_3x3_5x5/` were packed and removed (issue #180). The run is
partial and no claim rests on it (README, section n = 195).

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

### `out/n195_3x3_5x5/`

- Removed: `search/smooth-colouring/structure/pass18_noncyclic/out/n195_3x3_5x5` (163 files, 8461 bytes).
- What was searched: ncsat at n = 195, H = Z3^2 x Z5^2, split 2, `--aper`, budget 10^5 conflicts (720 tasks).
- Result: As committed: 81 `task_<id>.txt`, all UNSAT; 82 `task_<id>.unk` (UNKNOWN at the budget); 0 SAT. The other tasks were not run.
- Rerun:

```
# from this directory; resumable (task_<id>.txt skipped, .unk redone)
python ncsat.py 195 --G 3,3,5,5,13 --split 2 --aper --procs 5 --budget 100000 --outdir out/n195_3x3_5x5 > logs/n195_3x3_5x5_runN.log 2>&1
```

- Archive: `search/smooth-colouring/structure/pass18_noncyclic/out/n195_3x3_5x5.tar.gz` (SHA-256 of the archive `1a219d512dde29a3d6b6136ea93668477f7bc6fcdb658eb6ddbe54ba790ce439`).
- SHA-256 of the removed set (recipe at the end): `886cee2508484b6fbcf3d8d2928af193198ca271f531be2ffb9930ebec3f94c5`.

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

- Removed: 19 files (13725 bytes) under `search/smooth-colouring/structure/pass18_noncyclic/`: `logs/` (6 files), `out/` (13 files).
- Kept as plain files in those folders: 4 witness or witness-check files `wit*` (packed later into `cited.tar.gz`, last section).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass18_noncyclic/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass18_noncyclic/outputs.tar.gz` (19 files; SHA-256 of the archive `5a91a3c1427f0a04be91bd03b686d16762d4d5224af0be64863b8cd433d751e8`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `0fe0797a4f8c269c98f799019254c906db21f6627781972bc283cbb369028c35`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass18_noncyclic/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass18_noncyclic/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass18_noncyclic/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

## `cited.tar.gz` (issue #180, packing unit: files earlier units left loose)

- Removed: 12 files (3088 bytes) under `search/smooth-colouring/structure/pass18_noncyclic/`:
  `out/n105_a/wit_task_1.txt`,
  `out/n30_aper_2,2,3,3,5/wit_task_1.txt`,
  `out/n30_aper_2,2,9,5/wit_task_1.txt`,
  `out/n30_aper_4,3,3,5/wit_task_1.txt`,
  `wit/bad_w30.txt`,
  `wit/lift_3x3_25.txt`,
  `wit/lift_3x3_5x5.txt`,
  `wit/lift_9_25.txt`,
  `wit/lift_9_5x5.txt`,
  `wit/w30_2x2x3x3_aper.txt`,
  `wit/w30_2x2x9_aper.txt`,
  `wit/w30_4x3x3_aper.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; nothing else in `out/` or `wit/` is a loose file now (the earlier archives `out/n195_3x3_5x5.tar.gz` and `outputs.tar.gz` stay as they are). No audit reads these files: `audit_mixed15.py` C6 reads `../pass20_noncyclic/reduce20.log`, the output of `reduce20.py` on `wit/`, not the witnesses themselves.
- What was searched and the result (README, "Positive controls" and "n = 105"):
  - `ncsat.py 30 --G <G> --split 1 --aper --first` is SAT in under 0.3 s for G = Z2²×Z9×Z5, Z4×Z3²×Z5
    and Z2²×Z3²×Z5. The run outputs `out/n30_aper_<G>/wit_task_1.txt` are byte-identical to
    `wit/w30_2x2x3x3_aper.txt`, `wit/w30_2x2x9_aper.txt` and `wit/w30_4x3x3_aper.txt`; all three pass
    `check_nc.py` with X = 3000. `wit/bad_w30.txt`, a perturbed witness, is REJECTED.
  - n = 105: a case-(a) witness on Z3×Z5×Z7 (`out/n105_a/wit_task_1.txt`, header `n=105 G=3,5,7`)
    was lifted with `lift.py` to the four H (`wit/lift_3x3_25.txt`, `wit/lift_3x3_5x5.txt`,
    `wit/lift_9_25.txt`, `wit/lift_9_5x5.txt`); all five witnesses pass `check_nc.py` with X = 3000.
  - Later passes read `wit/`: `reduce20.py` (pass20_noncyclic README and MIXED_15.md; its log is
    what `audit_mixed15.py` C6 checks), `nc_descent.py` (pass20_descent README) and
    `check_reduce.py` / `whichcls.py` (pass19_noncyclic_B README).
- Rerun: `python ncsat.py 30 --G <G> --split 1 --aper --first` (README); the `--outdir` used, the
  copy into `wit/`, the n = 105 case-(a) command and the `lift.py` and `check_nc.py` arguments were
  not recorded. The commands in pass19_noncyclic_B, pass20_descent, pass20_noncyclic and MIXED_15.md
  that read `../pass18_noncyclic/wit/` need the archive unpacked first.
- Archive: `search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz` (12 files, 1505 bytes; SHA-256 of the archive `0c49f1efd9fac334cfe7953bbdca081713c0175eed1eadfd9941d3acf6137012`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass18_noncyclic/out/n105_a/wit_task_1.txt`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `fff14eb34aafea364b129456429133213de5f62ed6bf0d2d66a6658cecf3ad26`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
