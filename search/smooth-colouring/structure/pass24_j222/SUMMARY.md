# Pruned outputs

273 stray `wit_task_<id>.txt` files at the top of this directory were packed and removed (issue
#180). They are n = 30 witnesses written to the working directory during the per-task comparison
with jdfs (`logs/cmp_jdfs30.log`, kept: SAT counts 84/86/54/58, 0 disagreements). The four alpha wrote
into one folder, so equal task ids overwrote each other (273 files for 282 SAT tasks). The cited
witnesses `out/c30_222/wit_task_324.txt`, `out/c105_222/wit_task_494.txt` and `out/n195_222/ck.txt`
(read by `audit_jalpha.py` J7) are kept.

### top-level `wit_task_*.txt`

- Removed: `search/smooth-colouring/structure/pass24_j222` with grep filter `^search/smooth-colouring/structure/pass24_j222/wit_task_\d+\.txt$` (273 files, 28520 bytes).
- What was searched: n = 30 witnesses for alpha with alpha_r = 1: (3,2,1), (2,3,1), (2,1,2), (1,2,2), split 2.
- Result: Witness header lines: 76 x `30 2 3 3 2 5 1`, 85 x `30 2 2 3 3 5 1`, 54 x `30 2 2 5 2 3 1`, 58 x `30 3 2 5 2 2 1`.
- Rerun:

```
# from this directory: per alpha, the n = 30 run behind logs/cmp_jdfs30.log (README section 3);
# give --witdir <dir> so the witnesses do not land in the working directory
```

- Archive: `search/smooth-colouring/structure/pass24_j222/wit_task_n30.tar.gz` (SHA-256 of the archive `7d7ba6f6ea7e93489ab8e0173120dbf9f4e8ac1c0987b3144753f7b8b3765c27`).
- SHA-256 of the removed set (recipe at the end): `cfb87a0a8ad2b5857f0faa14f8893d7130863a31cc62c40f2f54c9cbca050bd1`.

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
