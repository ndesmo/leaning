# Pruned outputs

The logs, checkpoints and outputs listed below were packed into `outputs.tar.gz` and removed
(issue #180). Code, the files the audits read and the witness files `wit*` stay as plain files.

### `outputs.tar.gz` (logs and outputs)

- Removed: 5 files (5224 bytes) under `search/smooth-colouring/structure/pass16_cpsat_c/`: `out/` (5 files).
- Kept as plain files in those folders: `out/n195_c22_split2_table.log`, `out/n195_c22_split2_table.out` (read by the audits, code, or short summaries).
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass16_cpsat_c/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass16_cpsat_c/outputs.tar.gz` (5 files; SHA-256 of the archive `180073c35b9b89ae060cec22ea6c36731cca701b276ec7e047be262b12ada922`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `bca6322f1705c2b99ffddca8030542a2fef5c858c87909623137c70bbccf46e1`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass16_cpsat_c/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass16_cpsat_c/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass16_cpsat_c/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
