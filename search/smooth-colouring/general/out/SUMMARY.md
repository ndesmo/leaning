# Pruned outputs

Raw per-run control outputs of gtile7 were packed into one `.tar.gz` each and removed (issue #180).
Nothing a claim cites was lost: the summaries `g7_n195_hd243/ctl_splits.txt`,
`g7_n195_hd243/ctl_checks.txt`, `g7_n195_hd625/ctl_splits.txt` and `m27_hd81_controls.txt` stay as
plain files, and the archives hold the raw outputs and witnesses byte for byte. The 400 + 400
`part_*.txt` files that `audit_finite_level.py` reads were packed later into one `parts.tar.gz`
per folder (sections below); the audit reads them from the archives. The superseded runs
`old_unsound_sym/` and `run2_slowleaf/` were packed later into `old_unsound_sym.tar.gz` and
`run2_slowleaf.tar.gz` (sections at the end).

### `g7_n195_hd243/ctl_splits/`

- Removed: `search/smooth-colouring/general/out/g7_n195_hd243/ctl_splits` (119 files, 27687 bytes).
- What was searched: gtile7 p = 3 level 4 (hd = 243) positive controls at n = 12, 30, 60, 20 splits each.
- Result: 59/60 split runs EXISTS, all passing `direct_check3.py`; 13 genuine (4 at n = 12, 4 at n = 30, 5 at n = 60). Per-split lines in `g7_n195_hd243/ctl_splits.txt` (kept).
- Rerun:

```
# from general/: for n in 12 30 60, i in 0..19 (see the ctl_n*.txt headers and ctl_splits.txt)
./gtile7.exe n=$n p=3 hd=243 mode=coset split=$i/20 ...  > out/g7_n195_hd243/ctl_splits/n${n}_s$i.txt
python ../independent/g7tojson.py $n 3 4 <txt> <json>
python ../independent/direct_check3.py <json> ; python ../independent/liftcheck3.py <json>
```

- Archive: `search/smooth-colouring/general/out/g7_n195_hd243/ctl_splits.tar.gz` (SHA-256 of the archive `7765c4f3437c2cc8322c23ccbe259b909d6cc1018cf03b99b19343a68fa94174`).
- SHA-256 of the removed set (recipe at the end): `9d78cbd68f015b0816f77a82b78beb60d4be286d2ea93a82db3e4e6787c510a6`.

### `g7_n195_hd625/ctl_splits/`

- Removed: `search/smooth-colouring/general/out/g7_n195_hd625/ctl_splits` (133 files, 30989 bytes).
- What was searched: gtile7 p = 5 level 3 (hd = 625) positive controls at n = 25, 40, 45, 50, 20 splits each.
- Result: 52/80 split runs EXISTS; all 52 pass `direct_check3.py`; 36 genuine (n = 25: 16, n = 40: 4, n = 50: 16). Per-split lines in `g7_n195_hd625/ctl_splits.txt` (kept).
- Rerun:

```
# from general/out/g7_n195_hd625/
sh ctl_run.sh "25 40 45 50" 60
```

- Archive: `search/smooth-colouring/general/out/g7_n195_hd625/ctl_splits.tar.gz` (SHA-256 of the archive `4a1a44c49e0d3e63e74bb5960ad83adb109da74dcdcda6f108b6fdad262487e4`).
- SHA-256 of the removed set (recipe at the end): `1f1697a5b2bee176c59095e0dbec4c7e83f7e13c2b4b56e6c1706441ccaa040d`.

### `hd81_controls/`

- Removed: `search/smooth-colouring/general/out/hd81_controls` (121 files, 42382 bytes).
- What was searched: gtile7 hd = 81 (level 3, p = 3) positive controls: n = 30, 60, 99, 120, 150, 180 (20 splits each) and n = 162.
- Result: As classified in `m27_hd81_controls.txt` (kept), which FINITE_LEVEL.md quotes.
- Rerun:

```
# from general/ (header of out/m27_hd81_controls.txt)
for n in 30 60 99 120 150 180; for i in 0..19:
  timeout 60 ./gtile7.exe n=$n p=3 hd=81 mode=coset split=$i/20 limit=2000000000
timeout 500 ./gtile7.exe n=162 p=3 hd=81 mode=coset limit=5000000000
```

- Archive: `search/smooth-colouring/general/out/hd81_controls.tar.gz` (SHA-256 of the archive `8415976e314f0035c6c5864bd3cd8f0df672676595bb2bbc34026e3e608c82a6`).
- SHA-256 of the removed set (recipe at the end): `c3cb5d7323469cf041151ba7ccad6670c77fec369e7694ef26e911a487982935`.

### `g7_n195_hd243/part_*.txt`

- Removed: the 400 files `search/smooth-colouring/general/out/g7_n195_hd243/part_<k>.txt`, k = 0..399 (90884 bytes). The scripts `run.sh`, `run_b.sh`, `status.sh` and the logs stay.
- What was searched: gtile7 p = 3 level 4 (hd = 243, Z243 x Z65) at n = 195, split k/400.
- Result: 400/400 parts, every result NONE, nodes = 3.29e12, about 4.08e5 CPU-s (FINITE_LEVEL.md row p = 3, level 4).
- Rerun:

```
# from general/ (FINITE_LEVEL.md); resumable, skips finished parts, so unpack the archive first
sh out/g7_n195_hd243/run.sh 14 400
```

- Archive: `search/smooth-colouring/general/out/g7_n195_hd243/parts.tar.gz` (400 files; SHA-256 of the archive `73cde3d1a74c3e94fb2949f42ed989ad53e2189c2015f7ee944eb3a09f168a8d`), built from commit `5005fb30`.
- SHA-256 of the removed set (recipe at the end, with `C=5005fb30` and filter `/part_[0-9]+\.txt$`): `abf591ee66a09c4d7da8637e5d74cc603aa1b370f16ba6aea4d54ec9175339c5`.
- How the audit reads it: `audit_finite_level.py` opens the archive with Python's `tarfile` and reads every member in memory, so nothing needs unpacking. It checks that the archive holds only `part_<k>.txt` files (no `.tmp`), that each has exactly one `result=` line with `split=k/400`, that the ids are exactly 0..399, and that every result is NONE with the expected header. Its output is the same as when it read the plain files.

### `g7_n195_hd625/part_*.txt`

- Removed: the 400 files `search/smooth-colouring/general/out/g7_n195_hd625/part_<k>.txt`, k = 0..399 (88419 bytes). `run.sh`, `ctl_run.sh` and the logs stay.
- What was searched: gtile7 p = 5 level 3 (hd = 625, Z625 x Z39) at n = 195, split k/400.
- Result: 400/400 parts, every result NONE, nodes = 9.76e11, about 9.97e4 CPU-s (FINITE_LEVEL.md row p = 5, level 3).
- Rerun:

```
# from general/ (FINITE_LEVEL.md); resumable, so unpack the archive first
sh out/g7_n195_hd625/run.sh 14 400
```

- Archive: `search/smooth-colouring/general/out/g7_n195_hd625/parts.tar.gz` (400 files; SHA-256 of the archive `f01a97713e0884cbfa72ef03048818c088187fed44d02d885fa66e47921b565c`), built from commit `5005fb30`.
- SHA-256 of the removed set (recipe at the end, with `C=5005fb30` and filter `/part_[0-9]+\.txt$`): `7747b0336b38a9308a4f15ac32e46d527bc029498d830f4d6d4dc7fdd4660b57`.
- How the audit reads it: as for hd = 243.

## How the hashes were computed

Each removed set is hashed from the committed blobs at commit `2e03b438` (the last commit that holds
the files; `5005fb30` for the two `parts.tar.gz` sets), so the result does not depend on `core.autocrlf`. From the repository root, in Git Bash:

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

### `old_unsound_sym/`

- Removed: `search/smooth-colouring/general/out/old_unsound_sym` (20 files, 29653 bytes).
- What was searched: gtile run 1 of the |B| = 3 search (`m3_{cyc,nc}_*.txt`), whose leaf test tried only B itself, which is unsound when uB is not B + c; superseded and not used.
- Result: no EXISTS line (notes/smooth-colouring.md, run history).
- Archive: `search/smooth-colouring/general/out/old_unsound_sym.tar.gz` (20 files; SHA-256 of the archive `ba2f4289b4061ba3e640980a205a076d7f3600b6ddff1351430d4a55663f7fe0`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `cddffcafe0dc1f3b31c8ccb1fe4ec22467c5aeed3d86693c43a48f8f830b2fba`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/general/out/old_unsound_sym.tar.gz`.

## How the hash of `old_unsound_sym.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/general/out/old_unsound_sym.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/general/out/old_unsound_sym.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/general/out/old_unsound_sym.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

### `run2_slowleaf/`

- Removed: `search/smooth-colouring/general/out/run2_slowleaf` (20 files, 33266 bytes).
- What was searched: gtile run 2 of the |B| = 3 search (`m3_{cyc,nc}_*.txt`), with uncounted leaf work; superseded by `m3_{cyc,nc}_*.txt` (now in `m3_gtile4.tar.gz`) and not used.
- Result: no EXISTS line (notes/smooth-colouring.md, run history).
- Archive: `search/smooth-colouring/general/out/run2_slowleaf.tar.gz` (20 files; SHA-256 of the archive `cc46e023940ebf846dda87d4c20aa87995727a6934874fa8f768da7eae08e3c5`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `ca1a71875f56376058aaf37b840cfe2fd5786fea2d6c158071c4be499596bc1c`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/general/out/run2_slowleaf.tar.gz`.

## How the hash of `run2_slowleaf.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/general/out/run2_slowleaf.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/general/out/run2_slowleaf.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/general/out/run2_slowleaf.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).

### Driver logs and empty files

- Removed: 5 files (40 bytes), no archive: `search/smooth-colouring/general/out/` +
  `g7_n195_hd243/driver_b.log`,
  `g7_n195_hd243/run.out`,
  `g7_n195_hd625/driver.err`,
  `g7_n195_hd625/driver.log`,
  `val_n200_c3.txt`.
- What they held:
  - `g7_n195_hd243/driver_b.log` and `g7_n195_hd625/driver.log`: the closing count line of
    `run_b.sh` / `run.sh`, `400 result=NONE` (20 bytes each). The audit recounts this from
    `parts.tar.gz` (400/400 NONE in each folder).
  - `g7_n195_hd243/run.out`, `g7_n195_hd625/driver.err` and `val_n200_c3.txt` were empty (0 bytes).
    `val_n200_c3.txt` was added in pass 3 (commit `72df329a`); no command for it was recorded and
    nothing cites it.
- Rerun (from `general/`): `sh out/g7_n195_hd243/run_b.sh 14 400` and `sh out/g7_n195_hd625/run.sh 14 400`.
  FINITE_LEVEL.md gives `run.sh` for both folders; `run_b.sh` is the same driver with a third `SKIP`
  argument listing parts to skip (its header comment: "pass 14: same as run.sh, but skips parts listed
  in $SKIP"), and `driver_b.log` came from it. With the parts unpacked from `parts.tar.gz` either
  driver only prints the count line. The redirections into these files, and the `SKIP` list given to
  `run_b.sh`, were not recorded.
- SHA-256 of the removed set (recipe at the end of this file, with `C=471f4a3d`): `50129173b26c73ada86766e7c24109ed2fd11f04b85fcfdc550bc0f34f2dbbd0`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

## How the hash of the console logs and empty files was computed

The removed set is hashed from the committed blobs at commit `471f4a3d` (the last commit that holds
the files), so the result does not depend on `core.autocrlf`. Put the repository-relative paths
listed under "Removed" one per line in `list.txt`, then from the repository root, in Git Bash:

```
C=471f4a3d
LC_ALL=C sort list.txt | while IFS= read -r f; do
  echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done | sha256sum
```

Each line hashed is `<sha256 of the file>  <repository-relative path>`, sorted bytewise by path.
No archive was made: the files are small and everything in them is in a kept file. They are in the
git history; restore one with `git checkout 471f4a3d -- <path>`.

### gtile4 outputs of the |B| = 3 search: `m3_{cyc,nc}_*.txt`, `m3_pass2_{cyc,nc}.txt`, `todo_{cyc,nc}.txt`

- Removed: 24 files (50139 bytes): `search/smooth-colouring/general/out/` + `m3_cyc_<i>.txt` and
  `m3_nc_<i>.txt` for i = 0..9, `m3_pass2_cyc.txt`, `m3_pass2_nc.txt`, `todo_cyc.txt`, `todo_nc.txt`.
- What was searched: pass 1, run 3 of the |B| = 3 search with gtile4 (`m3_{cyc,nc}_<i>.txt`, slice
  i/10, dims 9,5,13 for `cyc` and 3,3,5,13 for `nc`, one line per B class); pass 2, the abandoned
  gtile4 driver `pass2.py` (`m3_pass2_{cyc,nc}.txt`). `todo_{cyc,nc}.txt` are B-class lists (one
  `B=` line each, 178 and 288 lines) in the `<classfile>` format `pass2.py` reads; they were added
  with `m3_pass2_{cyc,nc}.txt` in pass 2 (commit `4bb0db8d`), and nothing cites them.
- Result: run 3, 310 result=NONE and 4 result=TIMEOUT (132 + 1 in `cyc`, 178 + 3 in `nc`), no
  EXISTS, as notes/smooth-colouring.md (pass 1) states; `m3_pass2_{cyc,nc}.txt`, TIMEOUT at 10⁸
  (`cyc`: 12 TIMEOUT lines; `nc`: 34 TIMEOUT lines and one SKIP-subgroup line), to be ignored
  (notes, pass 2). Superseded by the
  gtile5 reduction; the cited `m3_pass2_gtile5_Z9_012.txt`, `m3_pass2_gtile5_Z33_nc.txt` and
  `m3_gtile6_crosscheck_Z9_012.txt` stay as plain files (the first and third are read by
  `audit_finite_level.py`).
- Rerun:

```
# from general/ (README.md); dims=3,3,5,13 for the nc files
gtile4 n=195 dims=9,5,13 B=all3 dil=1 limit=1000000000 slice=i/10
python pass2.py <tag> <dims> <classfile> <limit> <jobs> <exe>
```

  The redirections into `m3_{cyc,nc}_<i>.txt` and the arguments given to `pass2.py` were not recorded.
- Archive: `search/smooth-colouring/general/out/m3_gtile4.tar.gz` (24 files, 4870 bytes; SHA-256 of the archive `5428bed5147facaabf4408d10a3878952433732221e5b26b292266d775040197`), built from commit `9d43e23a`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/general/out/m3_cyc_0.txt`.
- SHA-256 of the removed set (recipe below, with `C=9d43e23a`): `eb4d1a61ff006594ca2e7595e25c333322865ab040eee59ff2f860656a0a4052`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/general/out/m3_gtile4.tar.gz`
  (also before rerunning `pass2.py`, which resumes from `m3_pass2_<tag>.txt`).
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

### gtile6 symmetry-gap cross-checks `x<n>_p<p>.txt`

- Removed: 11 files (71123 bytes): `search/smooth-colouring/general/out/` + `x156_p3.txt`,
  `x159_p3.txt`, `x162_p3.txt`, `x165_p3.txt`, `x174_p2.txt`, `x176_p2.txt`, `x178_p2.txt`,
  `x184_p2.txt`, `x186_p3.txt`, `x189_p3.txt`, `x192_p3.txt`.
- What was searched: pass 6, gtile6 coset mode (H = Z9 for p = 3, Z4 for p = 2), 20 splits each, at
  the n where dfs2 needed the symmetry-gap check (`independent/out/symgap_summary.txt`).
- Result: 20/20 NONE at n = 162, 189 (p = 3) and 176, 184 (p = 2); EXISTS in some split at
  n = 156, 159, 165, 186, 192 (p = 3) and 174, 178 (p = 2) (notes/smooth-colouring.md, pass 6;
  FINITE_LEVEL.md cites `x162_p3.txt` and `x189_p3.txt`). `x162_hd27_g7.txt` (gtile7, level 2) is a
  different run and stays as a plain file.
- Rerun (inferred from the header lines; the limit was not recorded):

```
# from general/, e.g.
sh run6.sh x162_p3 20 "n=162 p=3 hd=9 mode=coset"
sh run6.sh x174_p2 20 "n=174 p=2 hd=4 mode=coset"
```

- Archive: `search/smooth-colouring/general/out/x_gtile6.tar.gz` (11 files, 17152 bytes; SHA-256 of the archive `767237bfa5ca591bf5ae563ed940ee51c7ea1fecdc4d9b459062d612f39ee7cd`), built from commit `9d43e23a`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/general/out/x162_p3.txt`.
- SHA-256 of the removed set (recipe below, with `C=9d43e23a`): `f246d8e2414a3ab7b6952cbf787a241d1d645352059eaf82b300b6653ad20348`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/general/out/x_gtile6.tar.gz`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

## How the hashes of `m3_gtile4.tar.gz` and `x_gtile6.tar.gz` were computed

Each removed set is hashed from the committed blobs at commit `9d43e23a` (the last commit that holds
the files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash, with `A` the archive:

```
C=9d43e23a
tar tzf $A | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

Each archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o $A 9d43e23a -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf $A`: the paths inside are repository-relative, so the files return to their old places, and
they are listed in `search/smooth-colouring/.gitignore`, so they stay local. The files are also in
the git history (`git checkout 9d43e23a -- <path>`).
