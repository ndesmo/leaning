# Pruned outputs

273 stray `wit_task_<id>.txt` files at the top of this directory were packed and removed (issue
#180). They are n = 30 witnesses written to the working directory during the per-task comparison
with jdfs (`logs/cmp_jdfs30.log`, kept, now in `cited.tar.gz`: SAT counts 84/86/54/58, 0 disagreements). The four alpha wrote
into one folder, so equal task ids overwrote each other (273 files for 282 SAT tasks). The cited
witnesses `out/c30_222/wit_task_324.txt`, `out/c105_222/wit_task_494.txt` and `out/n195_222/ck.txt`
(read by `audit_jalpha.py` J7) are kept (the two witnesses were packed later into `cited.tar.gz`,
last section).

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

### top-level `wit_task_*.txt`

- Removed: `search/smooth-colouring/structure/pass24_j222` with grep filter `^search/smooth-colouring/structure/pass24_j222/wit_task_\d+\.txt$` (273 files, 28520 bytes).
- What was searched: n = 30 witnesses for alpha with alpha_r = 1: (3,2,1), (2,3,1), (2,1,2), (1,2,2), split 2.
- Result: Witness header lines: 76 x `30 2 3 3 2 5 1`, 85 x `30 2 2 3 3 5 1`, 54 x `30 2 2 5 2 3 1`, 58 x `30 3 2 5 2 2 1`.
- Rerun:

```
# from this directory: per alpha, the n = 30 run behind logs/cmp_jdfs30.log (README section 3);
# give --witdir <dir> so the witnesses do not land in the working directory
```

- Archive: `search/smooth-colouring/structure/pass24_j222/wit_task_n30.tar.gz` (SHA-256 of the archive `7d7ba6f6ea7e93489ab8e0173120dbf9f4e8ac1c0987b3144753f7b8b3765c27`).
- SHA-256 of the removed set (recipe at the end): `cfb87a0a8ad2b5857f0faa14f8893d7130863a31cc62c40f2f54c9cbca050bd1`.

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

A further 11 files were removed from git (issue #180) without an archive, because a tar.gz of them
would exceed 1 MB. They stay local: `.gitignore` lists them.

- Removed: 11 files (14330445 bytes) under `search/smooth-colouring/structure/pass24_j222/`, no archive:
  `logs/c105_222_first.log`,
  `logs/cmp_brute30_a.log`,
  `logs/cmp_brute30_b.log`,
  `logs/g105_222.log`,
  `logs/g105_222_run2.err`,
  `logs/n195_222_run1.err`,
  `logs/n195_222_run1.log`,
  `logs/n195_222_run2.err`,
  `logs/sample195.log`,
  `out/sample195/ck.txt`,
  `out/sample195/ids.txt`.
- Kept as plain files: code and scripts; `README.md`; `out/n195_222/ck.txt` (read by
  `audit_jalpha.py` J7); `out/g105_222/ck.txt` (the record behind "40872 of 40885 tasks finished,
  0 SAT"; with `logs/g105_222_run2.log`, all 40885 UNSAT); `out/cnt30_222.txt` (the per-task
  n = 30 counts behind "72 tasks with nonzero count"); the cited logs (`genuine30.log`,
  `genmask30.log`, `val_counts.log`, `cmp_brute30_nonzero.log`, `cmp_brute30_zero.log`,
  `cmp_jdfs30.log`, `witness_checks.log`, `structure_test.log`, `pids.txt`, and
  `n195_222_run2.log`, which LIFT.md cites); `g105_222_run2.log`; the witnesses `out/c30_222/`,
  `out/c105_222/`, `wit/`; `wit_task_n30.tar.gz`. (All of these except `out/n195_222/ck.txt`, the
  code, the docs and the archive were packed later into `cited.tar.gz`, last section.)
- What was searched and the result:
  - `logs/n195_222_run1.log`: console log of the first n = 195 (2,2,2) sweep. Final line
    `SUMMARY: tasks this run SAT 0 UNSAT/COUNT 123859 TIMEOUT 54 wall 3892.1s`; run2 (kept log, now in `cited.tar.gz`)
    decided the 54. Every task is in `out/n195_222/ck.txt` (kept).
  - `logs/g105_222.log`: console log of the n = 105 `--genuine` run. Final line
    `SUMMARY: tasks this run SAT 0 UNSAT/COUNT 40872 TIMEOUT 13 wall 1767.7s`; every task is in
    `out/g105_222/ck.txt` (kept; now in `cited.tar.gz`).
  - `logs/c105_222_first.log`: the plain n = 105 run that found `out/c105_222/wit_task_494.txt`
    (`SAT 1 UNSAT/COUNT 495`, wall 0.8 s).
  - `logs/cmp_brute30_a.log`, `logs/cmp_brute30_b.log`: two small early batches of the
    brute-force comparison (9 tasks, all equal, fail=0); the cited results are
    `cmp_brute30_nonzero.log` and `cmp_brute30_zero.log`.
  - `logs/sample195.log`, `out/sample195/ck.txt`, `out/sample195/ids.txt`: a 48-task sample at
    n = 195, all UNSAT in 0.0 s, which no text reports on.
  - `logs/*.err` (3): all empty.
- Rerun (from this directory; build as in README §3): `.\run195.ps1 -Threads 4 -TLimit 60 -Tag run1`
  on a fresh checkpoint (run1 took 3892 s wall, then run2 for the 54 timeouts);
  `./j3dfs.exe 105 3 2 5 2 7 2 --split 2 --genuine --threads 1 --tlimit 0 --ckpt out/g105_222/ck.txt
  --witdir out/g105_222` (the first run took 1768 s with 13 timeouts, which run2 finished in
  4852 s); the c105 run is `./j3dfs.exe 105 3 2 5 2 7 2 --split 2 --witdir out/c105_222` stopped at
  the first SAT (its exact flags were not recorded); `sh cmp_brute30.sh <ids>` for the comparison
  batches. Results are deterministic; the logs are not byte-reproducible (thread order, times).
  The sample command was not recorded.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `e7638f4f18cd0d8b4f97e40670e6f416070164af0e3c5df45516e934e7f777b9`.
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

- Removed: 17 files (3173846 bytes) under `search/smooth-colouring/structure/pass24_j222/`:
  `logs/cmp_brute30_nonzero.log`,
  `logs/cmp_brute30_zero.log`,
  `logs/cmp_jdfs30.log`,
  `logs/g105_222_run2.log`,
  `logs/genmask30.log`,
  `logs/genuine30.log`,
  `logs/n195_222_run2.log`,
  `logs/pids.txt`,
  `logs/structure_test.log`,
  `logs/val_counts.log`,
  `logs/witness_checks.log`,
  `out/c105_222/wit_task_494.txt`,
  `out/c30_222/wit_task_324.txt`,
  `out/cnt30_222.txt`,
  `out/g105_222/ck.txt`,
  `wit/bad2_c105_222.txt`,
  `wit/bad_c105_222.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; `out/n195_222/ck.txt` (read by `audit_jalpha.py` J7) and the earlier archive `wit_task_n30.tar.gz`.
- What was searched and the result (README §2.6 and "Validation"; the earlier sections of this file):
  - `logs/val_counts.log`: all 22 count instances of pass21/22 match (validation 1).
  - `logs/cmp_brute30_nonzero.log`, `logs/cmp_brute30_zero.log`: per-task counts against brute
    force at n = 30, the 72 tasks with nonzero count and 296 sampled zero tasks, identical
    (validation 2).
  - `logs/cmp_jdfs30.log`: per-task SAT/UNSAT against jdfs at n = 30, SAT counts 84/86/54/58,
    0 disagreements (validation 3).
  - `logs/witness_checks.log`, `out/c30_222/wit_task_324.txt`, `out/c105_222/wit_task_494.txt`,
    `wit/bad_c105_222.txt`, `wit/bad2_c105_222.txt`: the (2,2,2) positive controls (PASS) and the
    two corrupted copies (rejected) (validation 4).
  - `logs/structure_test.log`: `structure_test.py 20` (validation 5).
  - `logs/genuine30.log`, `logs/genmask30.log`: the `--genuine` / `--genmask` runs of §2.6.
  - `out/cnt30_222.txt`: the per-task n = 30 counts behind "72 tasks with nonzero count".
  - `out/g105_222/ck.txt` and `logs/g105_222_run2.log`: the n = 105 `--genuine` run, "40872 of
    40885 tasks finished, 0 SAT"; run2 decided the other 13 (final line
    `SUMMARY: tasks this run SAT 0 UNSAT/COUNT 13 TIMEOUT 0 wall 4851.7s`).
  - `logs/n195_222_run2.log`: run2 of the n = 195 sweep, which finished the 54 TIMEOUT tasks of
    run1 (final line `SUMMARY: tasks this run SAT 0 UNSAT/COUNT 54 TIMEOUT 0 wall 4791.2s`); LIFT.md
    cites it. Every n = 195 task is in `out/n195_222/ck.txt` (kept loose).
  - `logs/pids.txt`: the PIDs of the runs (README §4).
- Rerun (from this directory; build as in README §3): `val_counts.sh`, `cmp_brute30.sh`,
  `python structure_test.py 20`, `python check_j3.py <wit> 5000`, and the g105, c105 and n = 195
  commands in the earlier section "Removed without an archive". The exact `--genuine` /
  `--genmask` command lines behind `genuine30.log` and `genmask30.log` and the command that wrote
  `out/cnt30_222.txt` were not recorded.
- Archive: `search/smooth-colouring/structure/pass24_j222/cited.tar.gz` (17 files, 262987 bytes; SHA-256 of the archive `d6d33aa71cbe9cec5a0be5eb0b786e929b507b522d4f324a29015ef83855abe6`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass24_j222/logs/cmp_brute30_nonzero.log`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `d8a6ee9cb84586c98e33ea5c0a2998679d27f4ba7001bba6987ea527d2236320`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass24_j222/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass24_j222/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass24_j222/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
