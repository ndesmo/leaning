# Pruned outputs

The partial n = 195 checkpoints `out/n195_3x3_5x5/` were packed and removed (issue #180). The run is
partial and no claim rests on it (README, section n = 195).

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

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
- Kept as plain files in those folders: 4 witness or witness-check files `wit*`.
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
