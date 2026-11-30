# Pruned outputs

`local/out/` (simulated-annealing run logs of pass 2) was packed and removed (issue #180). No claim
rests on it: the notes record SA as a dead end (notes/smooth-colouring.md, pass 2).

### `out/`

- Removed: `search/smooth-colouring/local/out` (25 files, 3652 bytes).
- What was searched: `sa.rs` simulated annealing for periodic tilings, |B| = 5 and 13, several G and schedules, plus calibration runs (`cal*.txt`).
- Result: No tiling found (best collision count > 0 in every run); the calibration failed, as the journal records.
- Rerun:

```
# from local/ (usage line of sa.rs)
rustc -O sa.rs -o sa.exe
./sa.exe n=195 dims=3,25,13 m=5 seed=1 iters=200000000 [B=...] [Bmode=free|fixed|ap]
```

- Archive: `search/smooth-colouring/local/out.tar.gz` (SHA-256 of the archive `792530a9e2b5d9b26950c90c3dff3f79639fa5ac36e1a5a15a21959ce91ad8ae`).
- SHA-256 of the removed set (recipe at the end): `26fc8aa888373a8baef20a78702b41a2664fcc83c742676ed4807267129e859d`.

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
