# Pruned outputs

The logs, checkpoints and outputs listed below were packed into `outputs.tar.gz` and removed
(issue #180). Code, the files the audits read and the witness files `wit*` stay as plain files.

### `outputs.tar.gz` (logs and outputs)

- Removed: 11 files (8391 bytes) under `search/smooth-colouring/structure/pass8_level/`: `runs/` (11 files).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `../pass8_level.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `../pass8_level.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass8_level/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass8_level/outputs.tar.gz` (11 files; SHA-256 of the archive `b276139f3b525890cd27f8357f40787356691c6c358d67e6d5a78a5230ac3aca`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `3024829a5661519d2d2c7c4fa3471bd7ca2815eae7f08aa9465cd4d664f697be`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass8_level/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass8_level/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass8_level/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
