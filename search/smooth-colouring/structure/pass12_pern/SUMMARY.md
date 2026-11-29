# Pruned outputs

`w/` (295 witnesses) was packed into `w.tar.gz` and removed (issue #180). The witnesses are the FOUND
certificates of the per-n level sweep; `phaseB.txt`, `phaseA.txt` and `COMMANDS.txt` are kept.

### `w/`

- Removed: `search/smooth-colouring/structure/pass12_pern/w` (295 files, 127773 bytes).
- What was searched: Per-n level sweep, all (n, p) with p | n, n = 4..194 (and n = 205), levels 0..v_p(n/p)+2, stopping at the first FOUND.
- Result: 295 FOUND witnesses `w_<n>_<p>_L<l>.json`, each checked with `independent/direct_check3.py`; per-pair results in `phaseB.txt` / `phaseA.txt` (kept).
- Rerun:

```
# from this directory (COMMANDS.txt)
python pern.py phaseB.txt 3 3 120 range:4:194
python pern.py phaseA.txt 2 6 180 205 217 ...
```

- Archive: `search/smooth-colouring/structure/pass12_pern/w.tar.gz` (SHA-256 of the archive `1d0f37755b620c8031de45a63abfd63c7e6be51ba0d4eafbf4a5b85c0295c466`).
- SHA-256 of the removed set (recipe at the end): `ae0953367f547e6b51ae2164912396fe2a6ab1581a4a0079ac9151ab7397b5ee`.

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
