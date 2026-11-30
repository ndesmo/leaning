# Pruned outputs

The logs, checkpoints and outputs listed below were packed into `outputs.tar.gz` and removed
(issue #180). Code, the files the audits read and the witness files `wit*` stay as plain files.

### `outputs.tar.gz` (logs and outputs)

- Removed: 5 files (1402 bytes) under `search/smooth-colouring/structure/pass10_shifted/`: `out/` (5 files).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `../pass10_shifted.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `../pass10_shifted.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass10_shifted/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass10_shifted/outputs.tar.gz` (5 files; SHA-256 of the archive `de24565741ead3dd2985ae52a6599b502fdede1a1d8364a34d620cb8e7d1cdc8`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `0cf05584fc1a6a4abbb93fc10120e466aa0792e0c944d6af62b8fa54a8006f15`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass10_shifted/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass10_shifted/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass10_shifted/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
