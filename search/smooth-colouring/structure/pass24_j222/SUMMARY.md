# Pruned outputs

273 stray `wit_task_<id>.txt` files at the top of this directory were packed and removed (issue
#180). They are n = 30 witnesses written to the working directory during the per-task comparison
with jdfs (`logs/cmp_jdfs30.log` (in `outputs.tar.gz`): SAT counts 84/86/54/58, 0 disagreements). The four alpha wrote
into one folder, so equal task ids overwrote each other (273 files for 282 SAT tasks). The cited
witnesses `out/c30_222/wit_task_324.txt`, `out/c105_222/wit_task_494.txt` and `out/n195_222/ck.txt`
(read by `audit_jalpha.py` J7) are kept.

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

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

### `outputs.tar.gz` (logs and outputs)

- Removed: 23 files (17337359 bytes) under `search/smooth-colouring/structure/pass24_j222/`: `logs/` (19 files), `out/` (4 files).
- Kept as plain files in those folders: `out/n195_222/ck.txt` (read by the audits, code, or short summaries) and 3 witness or witness-check files `wit*`.
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass24_j222/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass24_j222/outputs.tar.gz` (23 files; SHA-256 of the archive `a995f548420e34cf30b09b41bcd38c0250872bb126dec68393603ed50a6e0ad1`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `490b916be7189f3a941f0db787c3845786e57b99744d026178fb63b16e1a4c4e`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass24_j222/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass24_j222/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass24_j222/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
