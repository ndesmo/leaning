# Pruned outputs

The partial n = 195 checkpoints `out/n195_3x3_5x5/` were packed and removed (issue #180). The run is
partial and no claim rests on it (README, section n = 195).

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
