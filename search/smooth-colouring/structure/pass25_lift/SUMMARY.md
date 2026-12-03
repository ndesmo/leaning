# Pruned outputs

The console logs of the lift-conjecture runs were removed from git (issue #180) without an archive,
because a tar.gz of them would exceed 1 MB. They stay local: `.gitignore` lists them. The
checkpoints that the sweep claims in `LIFT.md` §5 rest on are kept (now in `cited.tar.gz`, last section).

Later still (issue #180, packing unit) the files that the earlier units left loose, other than
those an audit reads and short summaries, were packed into `cited.tar.gz`; the section
`cited.tar.gz` at the end lists them.

- Removed: 20 files (8667511 bytes) under `search/smooth-colouring/structure/pass25_lift/`, no archive:
  `out/c42/run.err`,
  `out/c42/run.log`,
  `out/c66/run.err`,
  `out/c66/run.log`,
  `out/f70/run.err`,
  `out/f70/run.log`,
  `out/f78/run.err`,
  `out/f78/run.log`,
  `out/g42/run.err`,
  `out/g42/run.log`,
  `out/g66/run.err`,
  `out/g66/run.log`,
  `out/g70/run.err`,
  `out/g70/run.log`,
  `out/g78/run.err`,
  `out/g78/run.log`,
  `out/m30_1/run.log`,
  `out/m30_2/run.log`,
  `out/m30_4/run.log`,
  `out/m42_4/run.log`.
- Kept as plain files: `LIFT.md`, `lines.py`; the checkpoints `out/{g42,g66,g70,g78,c42,c66}/ck.txt`
  (distinct done ids, all UNSAT, and the weight sums |G|² of the genuine sweeps; the c42 weighted
  count and the partial c66 counts); the witnesses `out/*/wit_task_0.txt`;
  `out/lines_wit.log`, `out/lines_random.log` (all packed later into `cited.tar.gz`, last section).
- What was searched and the result: one `run.log` per run (header, one line per task, final
  `SUMMARY` line) and `run.err` (all 8 empty). Final lines: g42 `SAT 0 UNSAT/COUNT 11050
  TIMEOUT 0` (wall 0.2 s), g66 `SAT 0 UNSAT/COUNT 24650 TIMEOUT 0` (1.2 s), g70 `SAT 0
  UNSAT/COUNT 24050 TIMEOUT 0` (1.0 s), g78 `SAT 0 UNSAT/COUNT 33490 TIMEOUT 0` (2.7 s), c42
  `SAT 0 UNSAT/COUNT 11050 TIMEOUT 0` (2.4 s), c66 stopped early (no SUMMARY line), and f70, f78,
  m30_1, m30_2, m30_4, m42_4 `SAT 1` each, in under 1 s.
- Rerun: the commands in `LIFT.md` §5, with stdout to `out/<run>/run.log` and stderr to
  `out/<run>/run.err`; the c42 and c66 count runs are
  `$J 42 2 2 3 2 7 2 --split 2 --alllarge --count --ckpt out/c42/ck.txt` and the same for
  `66 2 2 3 2 11 2` (reconstructed from the log headers; c66 was stopped by hand). Each run takes
  seconds. Results are deterministic; line order and times are not.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `3a7cb26e40e125f24779c3c2aa230ad3ac4aadd497636609bea9a211fafcaa95`.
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

- Removed: 14 files (6980453 bytes) under `search/smooth-colouring/structure/pass25_lift/`:
  `out/c42/ck.txt`,
  `out/c66/ck.txt`,
  `out/f70/wit_task_0.txt`,
  `out/f78/wit_task_0.txt`,
  `out/g42/ck.txt`,
  `out/g66/ck.txt`,
  `out/g70/ck.txt`,
  `out/g78/ck.txt`,
  `out/lines_random.log`,
  `out/lines_wit.log`,
  `out/m30_1/wit_task_0.txt`,
  `out/m30_2/wit_task_0.txt`,
  `out/m30_4/wit_task_0.txt`,
  `out/m42_4/wit_task_0.txt`.
- Kept as plain files: code, scripts, `README.md` and this file; nothing in `out/` is a loose file now. No audit reads these files.
- What was searched and the result (LIFT.md §5; the section above):
  - `out/g42/ck.txt`, `out/g66/ck.txt`, `out/g70/ck.txt`, `out/g78/ck.txt`: the genuine sweeps
    (11050, 24650, 24050, 33490 tasks, all UNSAT, weight sums |G|²).
  - `out/c42/ck.txt`: the n = 42 `--count --alllarge` run (weighted total 56171520);
    `out/c66/ck.txt`: the partial n = 66 count run (nonzero counts, stopped early).
  - `out/f70/wit_task_0.txt`, `out/f78/wit_task_0.txt`, `out/m30_1/wit_task_0.txt`,
    `out/m30_2/wit_task_0.txt`, `out/m30_4/wit_task_0.txt`, `out/m42_4/wit_task_0.txt`: the
    witnesses, each `check_j3` PASS.
  - `out/lines_wit.log`, `out/lines_random.log`: the `lines.py` outputs.
- Rerun: the commands in LIFT.md §5 and in the section above (`$J` is pass24's `j3dfs.exe`);
  each run takes seconds.
- Archive: `search/smooth-colouring/structure/pass25_lift/cited.tar.gz` (14 files, 593798 bytes; SHA-256 of the archive `dfc03773f7d9c8b60e63c8d1235f5fa4b7dd870e829fd4f7e6347d2c224d9821`), built from commit `d754b079`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/structure/pass25_lift/out/c42/ck.txt`.
- SHA-256 of the removed set (recipe below, with `C=d754b079`): `5f468cfaeed1d318cc7d41e94b3483ded93bacd2cb15723503cae2b4a6ac0e90`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/structure/pass25_lift/cited.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### How the hash of `cited.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `d754b079` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=d754b079
tar tzf search/smooth-colouring/structure/pass25_lift/cited.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass25_lift/cited.tar.gz d754b079 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout d754b079 -- <path>`).
