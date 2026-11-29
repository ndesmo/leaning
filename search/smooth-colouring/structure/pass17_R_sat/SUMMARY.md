# Pruned outputs

Only the n = 30 control checkpoints `out/t30/` were packed and removed (issue #180). The 9435
`out/n195_R/task_*.txt` checkpoints stay as plain files: `audit_mixed15.py` (C1) reads every one of
them, and MIXED_15.md cites them.

### `out/t30/`

- Removed: `search/smooth-colouring/structure/pass17_R_sat/out/t30` (28 files, 2466 bytes).
- What was searched: rsat positive control at n = 30, (p, q, r) = (2, 3, 5), split 1.
- Result: 18 psi(2) orbits: 10 SAT, 8 UNSAT; 10 witnesses `wit_task_<id>.txt` (README control table).
- Rerun:

```
# from this directory
python rsat.py 30 2 3 5 --split 1 --outdir out/t30
```

- Archive: `search/smooth-colouring/structure/pass17_R_sat/out/t30.tar.gz` (SHA-256 of the archive `d9c4aa13ca2f72a5ddd25c1b52ec4da1050aca58bc2a78d7b6d97c67146e65dc`).
- SHA-256 of the removed set (recipe at the end): `7d8cb9ed4af7b283b83df743c0797cb9daf872a383a2c2804e5ba68bcfe7a969`.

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
