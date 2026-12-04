# Pruned outputs

The jcnf n = 30 witness directory `out/v30w/` was packed and removed (issue #180). The task lists and
results in `out/v30/`, `out/c105/`, `out/n195/` and all of `logs/` are kept.

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

### `out/v30w/`

- Removed: `search/smooth-colouring/structure/pass23_jcheck/out/v30w` (332 files, 70546 bytes).
- What was searched: jcnf (CaDiCaL) on every split-2 task of the five alpha at n = 30, an independent check of jdfs.
- Result: 322 SAT witnesses `wit_30_<cfg>_task_<id>.txt`, all PASS `check_j.py` with X = 1000 (`logs/witcheck_v30.log`, kept, now in `cited.tar.gz`: 322 PASS), plus per-config `res_*.txt` / `sattasks_*.txt` copies; 0 disagreements with jdfs (`logs/cmp_v30.log` (in `outputs.tar.gz`)).
- Rerun:

```
# from this directory (README)
# per config: python tasks_from_ck.py $J/v30_$1/ck.txt out/v30/tasks_$1.txt
#   python jcnf.py 30 $2 $3 $4 $5 $6 tasks out/v30/tasks_$1.txt out/v30/res_$1.txt --witdir out/v30w
X=1000 ./checkwits.sh out/v30w
```

- `./checkwits.sh out/v30w` needs the archive unpacked first (`tar xzf` from the repository root).

- Archive: `search/smooth-colouring/structure/pass23_jcheck/out/v30w.tar.gz` (SHA-256 of the archive `ef75d46a47adc027a71d3029067f5610696b314811c9c80350a9ae44d11d3f2a`).
- SHA-256 of the removed set (recipe at the end): `3a2cd499278f12a9401cc4f50e15ec183543488b6e2d5de667d777b2985db120`.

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

- Removed: 77 files (1725492 bytes) under `search/smooth-colouring/structure/pass23_jcheck/`: `logs/` (24 files), `out/` (53 files).
- Kept as plain files in those folders: 5 witness or witness-check files `wit*` (packed later into `cited.tar.gz`, last section).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass23_jcheck/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass23_jcheck/outputs.tar.gz` (77 files; SHA-256 of the archive `74c34bb39fcf3afef264657ef1bc922dd412e328676458ccf8358d79ed9e5b17`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `69e9a326d55a207a54061174d4d8d0448c6f000b31f75ed8b6db30006908bc28`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass23_jcheck/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass23_jcheck/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass23_jcheck/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

## `cited.tar.gz` (issue #180, packing unit: files earlier units left loose)

- Removed: 5 files (16343 bytes) under `search/smooth-colouring/structure/pass23_jcheck/`:
  `logs/witcheck_c105.log`,
  `logs/witcheck_v30.log`,
  `out/c105/wit_105_32725_task_1356.txt`,
  `out/c105/wit_105_32725_task_7409.txt`,
  `out/c105/wit_105_32725_task_7464.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; the earlier archives `out/v30w.tar.gz` and `outputs.tar.gz`. No audit reads the packed files.
- What was searched and the result (README, validation items 2 and 3):
  - `logs/witcheck_v30.log`: all 322 jcnf n = 30 witnesses (in `out/v30w.tar.gz`) pass
    `../pass21_jalpha/check_j.py` with X = 1000 (322 `RESULT PASS` lines, 0 FAIL).
  - `out/c105/wit_105_32725_task_1356.txt`: the n = 105 (2,1,2) positive control, SAT in 69 s,
    passes check_j with X = 2000 (`logs/witcheck_c105.log`, two `RESULT PASS` blocks).
    `out/c105/wit_105_32725_task_7409.txt`: task 7409, also SAT. `out/c105/wit_105_32725_task_7464.txt`:
    a witness for task 7464, which the README records as still running at hand-off; no check of it
    was recorded.
- Rerun (from this directory, README "Reproduce"): `X=1000 ./checkwits.sh out/v30w` (after unpacking
  `out/v30w.tar.gz`); `python jcnf.py 105 3 2 7 2 5 tasks out/c105/pos_32725.txt out/c105/res_pos_32725.txt --witdir out/c105 --tlimit 600`
  (the task list is in `outputs.tar.gz`); `python ../pass21_jalpha/check_j.py out/c105/wit_105_32725_task_1356.txt 2000`.
  The command that wrote `logs/witcheck_c105.log` was not recorded.
- Archive: `search/smooth-colouring/structure/pass23_jcheck/cited.tar.gz` (5 files, 2131 bytes; SHA-256 of the archive `f1b11a8da945b183e673c15e8d6dbdf9668b6b732aef4610083d4e017158bf87`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass23_jcheck/logs/witcheck_c105.log`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `370ae3d14af84735145549b395affa7a97a916fed2d7f3ca5a82a2ddff60654b`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass23_jcheck/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass23_jcheck/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass23_jcheck/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
