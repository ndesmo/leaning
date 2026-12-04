# Pruned outputs

Three task lists and three superseded small logs were removed from git (issue #180) without an
archive, because a tar.gz of them would exceed 1 MB. They stay local: `.gitignore` lists them.

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

- Removed: 6 files (6475087 bytes) under `search/smooth-colouring/structure/pass25_j222b/`, no archive:
  `logs/brute30_b.log`,
  `logs/n195_sweep1.log`,
  `logs/val_counts_b.log`,
  `out/tasks105.txt`,
  `out/tasks195.txt`,
  `out/tasks30.txt`.
- Kept as plain files: code and scripts; `README.md`; every file the README cites:
  `out/map195.txt` and `out/map30.txt` (the task bijection with j3dfs), `out/cnt30.txt` (per-task
  n = 30 counts), `out/h_dec.txt`, `out/h_inc.txt`, `out/hard28.txt`, `out/sample195.txt`,
  `out/sample195_ids.txt`, `out/bad*_c30.txt`, the witnesses `out/c30/`, `out/c105/`,
  `logs/val_counts_b_final.log`, `logs/cmp_brute30_b.log`, `logs/c105_unfixed_task182.log`,
  `logs/n195_sweep2.log`, `logs/pids.txt` (all packed later into `cited.tar.gz`, last section).
- What was searched and the result:
  - `out/tasks30.txt`, `out/tasks105.txt`, `out/tasks195.txt`: the split-2 task lists of
    `cover.exe` (6290, 40885 and 123913 tasks, one `task <id> <ψ2> <ψ3> weight <w>` line each).
    The task counts and weight sums are stated in the README, and the kept `--map` outputs (now in `cited.tar.gz`)
    match them task by task to j3dfs. `out/map195.txt` repeats 54 lines (123967 lines, 123913
    distinct): deduplicate with `sort -u` before counting tasks or summing weights.
  - `logs/val_counts_b.log`: byte-identical to the kept `logs/val_counts_b_final.log` (now in `cited.tar.gz`) (23/23 OK).
  - `logs/brute30_b.log`: three early brute-force tasks (counts 0, 192, 144, all equal); the cited
    comparison is `logs/cmp_brute30_b.log`.
  - `logs/n195_sweep1.log`: the two header lines of sweep 1 (`todo 116705 tasks (7208 already
    done in ckpt)`).
- Rerun (from this directory; build `rustc -O -C target-cpu=native cover.rs -o cover.exe`):
  `./cover.exe 30 2 2 3 2 5 2 --split 2 --list > out/tasks30.txt 2>&1`,
  `./cover.exe 105 3 2 5 2 7 2 --split 2 --list > out/tasks105.txt`,
  `./cover.exe 195 3 2 5 2 13 2 --split 2 --list > out/tasks195.txt` (reconstructed from the
  `--list` option and the file headers; deterministic, seconds); `./val_counts_b.sh`;
  `./run195.sh` writes `logs/n195_sweep1.log`.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `59d7b77ad2b4c2cea2d4622887310c65cac98c1763a34c1c894af16797dc5515`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of the removed set was computed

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

- Removed: 17 files (3053716 bytes) under `search/smooth-colouring/structure/pass25_j222b/`:
  `logs/c105_unfixed_task182.log`,
  `logs/cmp_brute30_b.log`,
  `logs/n195_sweep2.log`,
  `logs/pids.txt`,
  `logs/val_counts_b_final.log`,
  `out/bad1_c30.txt`,
  `out/bad2_c30.txt`,
  `out/c105/wit_task_182.txt`,
  `out/c30/wit_task_1360.txt`,
  `out/cnt30.txt`,
  `out/h_dec.txt`,
  `out/h_inc.txt`,
  `out/hard28.txt`,
  `out/map195.txt`,
  `out/map30.txt`,
  `out/sample195.txt`,
  `out/sample195_ids.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; nothing in `out/` or `logs/` is a loose file now. No audit reads these files.
- What was searched and the result (README; the section above):
  - `out/map195.txt`, `out/map30.txt`: the task bijection with j3dfs (`--map`) at n = 195 and 30.
    `out/map195.txt` repeats 54 lines (123967 lines, 123913 distinct): deduplicate with `sort -u`
    before counting tasks or summing weights.
  - `out/cnt30.txt`: per-task n = 30 counts (6290 tasks, compared with j3dfs through `out/map30.txt`,
    0 disagreements).
  - `out/hard28.txt` (28 task ids), `out/h_dec.txt`, `out/h_inc.txt`: the phase-1 order test on 28
    hard tasks, 0 of 28 finished within 20 s in decreasing order against 23 of 28 in increasing
    order (README §2).
  - `out/sample195.txt`, `out/sample195_ids.txt`: the 3000-task random sample at n = 195 (older
    decreasing-order binary, 5 s limit): 2555 refuted at task start, 341 cheaply, 104 timed out.
  - `out/bad1_c30.txt` (ψ(5) altered), `out/bad2_c30.txt` (ψ(7) and ψ(11) swapped): corrupted
    witnesses for the checker; `out/c30/wit_task_1360.txt` and `out/c105/wit_task_182.txt`: the
    positive-control witnesses (both PASS).
  - `logs/val_counts_b_final.log` (23/23 OK), `logs/cmp_brute30_b.log` (per task against brute
    force; last line `OK 172 MISMATCH 0`), `logs/c105_unfixed_task182.log` (the 1500 s unfixed n = 105
    run, killed with the session, so that control is unresolved), `logs/n195_sweep2.log` (the stale
    log of an accidental duplicate run), `logs/pids.txt` (README §4).
- Rerun (from this directory; build `rustc -O -C target-cpu=native cover.rs -o cover.exe`):
  `./val_counts_b.sh`, `./cmp_brute30_b.sh`, `./run195.sh`, and the commands in the README; the
  command lines that wrote `out/h_*.txt`, `out/hard28.txt`, `out/sample195*.txt` and the `--map`
  files are given in the README where recorded and were otherwise not recorded.
- Archive: `search/smooth-colouring/structure/pass25_j222b/cited.tar.gz` (17 files, 735477 bytes; SHA-256 of the archive `1efa897a0f727ce7679779e71ed720b5a838d79badc8d1c41cce3e6fd081f648`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass25_j222b/logs/c105_unfixed_task182.log`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `36757bc52d51cf6b930378b70d677a296a4580c74ab595e506d899097a38a237`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass25_j222b/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass25_j222b/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass25_j222b/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
