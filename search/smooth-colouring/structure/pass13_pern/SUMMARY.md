# Pruned outputs

The logs, checkpoints and outputs listed below were packed into `outputs.tar.gz` and removed
(issue #180). Code, the files the audits read and the witness files `wit*` stay as plain files.

### `outputs.tar.gz` (logs and outputs)

- Removed: 14 files (363159 bytes) under `search/smooth-colouring/structure/pass13_pern/`: `logs/` (14 files).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass13_pern/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass13_pern/outputs.tar.gz` (14 files; SHA-256 of the archive `f7f724f1788c042e7bd2df6b1a0f9dbb7e1a2a1e084df0380b9716a5fe5a79b0`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `33eca7d9be0d6106966c3038bd08f4f1be623b7bbab92b8cd9c0d300affca47d`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass13_pern/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass13_pern/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass13_pern/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

### Console output of the L1 sweep and an empty `.out`

- Removed: 2 files (303 bytes), no archive: `search/smooth-colouring/structure/pass13_pern/` +
  `L1_sweep.stdout`,
  `L2_205_41.out`.
- What they held, and where it still is:
  - `L1_sweep.stdout` (13 lines): the `RUN n=... p=... L1 <result>` lines that `pern13.py` prints.
    Each is the start of a line of `L1_sweep.txt` (kept), which continues it with ` :: ` and the
    `dfs3` result line.
  - `L2_205_41.out`: empty (the run was killed while still in setup; `README.md` records this).
- Rerun (from this directory, commands from `README.md`): the `python pern13.py L1_sweep.txt ...`
  line prints the `RUN` lines. The redirection of stdout into `L1_sweep.stdout` was not recorded; it
  is inferred from the file contents. The sweep is not byte-reproducible: it was stopped by hand and
  used per-run timeouts.
- SHA-256 of the removed set (recipe below, with `C=53ff0a63`, and in place of the `tar tzf ...`
  file list the two paths listed under "Removed", repository-relative, one per line):
  `68dda0f52a221132c51a8572c8e0b289e745c831c0acace78d879a1d740946e4`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.
