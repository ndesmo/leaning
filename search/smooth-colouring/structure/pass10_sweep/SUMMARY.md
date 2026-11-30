# Pruned outputs

The logs, checkpoints and outputs listed below were packed into `outputs.tar.gz` and removed
(issue #180). Code, the files the audits read and the witness files `wit*` stay as plain files.

### `outputs.tar.gz` (logs and outputs)

- Removed: 46 files (27876857 bytes) under `search/smooth-colouring/structure/pass10_sweep/`: `ck/` (29 files), `n195/` (5 files), `out_pass11/` (12 files).
- Kept as plain files in those folders: `n195/summary.txt`, `out_pass11/RESUME.txt`, `out_pass11/drive.sh` (read by the audits, code, or short summaries).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass10_sweep/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass10_sweep/outputs.tar.gz` (46 files; SHA-256 of the archive `17d33ee1fe97dd00d2000f669c156101c82fe5d2537a0ce2620b9c07df3f1075`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `fb9ca4734ba928d45c45dcc2a06517923576a94d7963ea14902b36647d1b08a7`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass10_sweep/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass10_sweep/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass10_sweep/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
