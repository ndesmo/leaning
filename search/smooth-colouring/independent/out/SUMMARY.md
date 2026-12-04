# Pruned outputs

Witness folders of dfs2/dfs3 were packed into one `.tar.gz` each and removed (issue #180). They are
existence certificates (FOUND colourings checked by `direct_check.py` / `direct_check3.py`), so they
are kept in full inside the archives. Everything `audit_finite_level.py` reads
(`dfs2_n195_p*.txt`, `dfs3_*.log.gz`, `nosym_n195_p3_coverage.txt`, the `.log.gz` files in `p8/` and `p9/`) is untouched.
The command `python lemmaK_witness.py ... ../../independent/out/dfs3_w/*.json` in
`structure/pass8_level.md` needs `tar xzf search/smooth-colouring/independent/out/dfs3_w.tar.gz`
first (from the repository root).

### `dfs2_w/`

- Removed: `search/smooth-colouring/independent/out/dfs2_w` (107 files, 44253 bytes).
- What was searched: dfs2 positive controls (small n, p | n).
- Result: 107 FOUND witnesses `w_<n>_<p>.json`, each checked by `direct_check.py` (log `dfs2_controls.txt`, kept).
- Rerun:

```
# from independent/
sh dfs2_controls.sh
```

- Archive: `search/smooth-colouring/independent/out/dfs2_w.tar.gz` (SHA-256 of the archive `3d21ca2ce66084aed51e60d893a245d70f38a7e417696109e4713adf0aba93b0`).
- SHA-256 of the removed set (recipe at the end): `9529ff71b0729413ed6b43e57fe4f8e56d2a47e1c1043788c916efe027c566db`.

### `dfs3_w/`

- Removed: `search/smooth-colouring/independent/out/dfs3_w` (161 files, 68174 bytes).
- What was searched: dfs3 level-L positive controls.
- Result: 161 FOUND witnesses `w_<n>_<p>_L<l>.json`, checked by `direct_check3.py` (logs `dfs3_controls*.txt`, kept); inputs of the Lemma K witness check in `structure/pass8_level.md`.
- Rerun:

```
# from independent/
sh dfs3_controls.sh
```

- Archive: `search/smooth-colouring/independent/out/dfs3_w.tar.gz` (SHA-256 of the archive `03577e18cf9cf7a43d62dfb89f4934085602b5dcd015b11343041e37561a0886`).
- SHA-256 of the removed set (recipe at the end): `d3f1d68e5d26e155f2da317d13f97d364694d346fd3a154f969b62513e66e526`.

### `p13/w/`

- Removed: `search/smooth-colouring/independent/out/p13/w` (73 files, 20142 bytes).
- What was searched: pass-13 dfs3 controls (genuine and symmetric-gap witnesses; n = 162 level 3).
- Result: 73 witnesses (50 `_sym`, 19 `_genu`, 3 `g*`, `w_162_3_L3.json`); see `p13/README.md` and its `ctl_*.txt` (kept).
- Rerun:

```
# from independent/ (see out/p13/README.md)
python p13_controls.py ...
./dfs3_p13a.exe 162 3 --level 3 --threads 6 --split 2 --out out/p13/w/w_162_3_L3.json --log out/p13/dfs3_162_3_L3.log
```

- Archive: `search/smooth-colouring/independent/out/p13/w.tar.gz` (SHA-256 of the archive `d998aabc8779f491636b069c26cad6f7ca6fe60c56db7e45ca9787734f7fce7d`).
- SHA-256 of the removed set (recipe at the end): `5a10cbed9ece50c9509e4fc6da57eab9171dc7c053c51660e538e2d37dc0dddb`.

### `p8/w/`

- Removed: `search/smooth-colouring/independent/out/p8/w` (12 files, 4189 bytes).
- What was searched: pass-8 dfs3 p = 5 level 3 controls.
- Result: 12 FOUND witnesses, checked (`p8/controls_p5_L3.txt`, `p8/controls_p5_L3_levelcheck.txt`, kept).
- Rerun:

```
# from independent/ (out/pass8_runs.txt, line 52)
./dfs3.exe n 5 --level 3 --threads 21 --split 2 --out out/p8/w/w_n_5_L3.json ; python direct_check3.py <json>
```

- Archive: `search/smooth-colouring/independent/out/p8/w.tar.gz` (SHA-256 of the archive `10d4882c7d88c97b249f4f20b6f55889ea3b51b19035b04c9c987766044890d0`).
- SHA-256 of the removed set (recipe at the end): `da6a7bddd9583fff05a49e4e4423f0105a359fc6ba42b1b8eacea46f329570ee`.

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

### Console logs of the pass-8 and pass-9 dfs3 runs

- Removed: 6 files (1565 bytes), no archive: `search/smooth-colouring/independent/out/` +
  `p8/dfs3_n195_p5_L3_s2.err`,
  `p8/dfs3_n195_p5_L3_s2.out`,
  `p8/nosymF_n195_p3_L2.err`,
  `p8/nosymF_n195_p3_L2.out`,
  `p9/run_p3_L4.stdout`,
  `p9/run_p5_L3.stdout`.
- What they held: the stderr/stdout of the runs whose logs stay (`p8/nosymF_n195_p3_L2.log.gz`,
  `p8/dfs3_n195_p5_L3_s2.log.gz`, `p9/dfs3_n195_p3_L4_s2.log.gz`, `p9/dfs3_n195_p5_L3_s2.log.gz`, all
  read by `audit_finite_level.py`). Every line is also in a kept file:
  - the setup lines (|G|, |S|, constraints, |Gamma|, split, tasks, `resume: skipping 8994 tasks`,
    `--first: var0 = prime 2 restricted to 9 values [...]`) are in `pass8_runs.txt` and
    `pass9_runs.txt` and in the `START` line of each log;
  - the final `dfs3 ... result=NONE ...` lines of `p8/nosymF_n195_p3_L2.out` and of the two `p9/`
    `.stdout` files are the last lines of the corresponding `.log.gz` and are quoted in
    `pass8_runs.txt` / `pass9_runs.txt`;
  - `p8/dfs3_n195_p5_L3_s2.out` held only `exit=124`, which `pass8_runs.txt` records (killed by the
    timeout at 2100 s, 8994/11149 tasks done).
- Rerun (from `independent/`, commands from `out/pass8_runs.txt` and `out/pass9_runs.txt`): the
  `dfs3.exe` lines there, for example
  `timeout 2100 ./dfs3.exe 195 5 --level 3 --threads 21 --split 2 --log out/p8/dfs3_n195_p5_L3_s2.log`.
  The redirections of stdout/stderr into these files (and the `exit=` line) were not recorded;
  they are inferred from the file contents. The output is not byte-reproducible: it contains
  wall-clock `secs=`, and the pass-8 p = 5 run was stopped by a timeout.
- SHA-256 of the removed set (recipe at the end, with `C=471f4a3d`): `c49d60c6aa4c2cd001151e8ea4622d31ac38a15bfebe4519a6e7ff904d94ae8f`.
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

### CP-SAT witnesses `w_*.json`, `w30.json`, `r*.json`

- Removed: 65 files (19552 bytes): `search/smooth-colouring/independent/out/` + the 61 files
  `w_<n>_<p>.json` (27 with p = 3, 23 with p = 5, 11 with p = 13), `w30.json`, `r60.json`,
  `r105.json`, `r130.json`.
- What was searched: pass-4 CP-SAT positive controls (`cpsat_coset.py`), n = 3m for m ≤ 27,
  n = 5m for m ≤ 29 with 5 ∤ m, n = 13m for m ≤ 11.
- Result: the 61 `w_<n>_<p>.json` are the witnesses that notes/smooth-colouring.md (pass 4) counts
  as "61 witnesses pass `direct_check.py` and `check_general.py`"; the per-case lines are in
  `controls.txt` and `controls13.txt` (kept). `w30.json` is byte-identical to `w_30_3.json`.
  `r60.json`, `r105.json` and `r130.json` are witnesses in the same format for n = 60, 105, 130
  (p = 5), different from `w_60_5.json`, `w_105_5.json`, `w_130_5.json`; they were added with the
  others in pass 4 (commit `7550978c`), no command for them was recorded and nothing cites them.
- Rerun:

```
# from independent/
sh controls.sh ; sh controls13.sh
```

- Archive: `search/smooth-colouring/independent/out/cpsat_w.tar.gz` (65 files, 5973 bytes; SHA-256 of the archive `6dd02f40323274dea4efcd5e34a505f31e9c280daa0d755053bd71c8a8da9041`), built from commit `9d43e23a`. Member paths are the old repository-relative paths, e.g. `search/smooth-colouring/independent/out/w_30_3.json`.
- SHA-256 of the removed set (recipe below, with `C=9d43e23a`): `69bc25e950f47b4befadba6520ac48d3622e730da89c797db032c131ff427157`.
- Unpack from the repository root: `tar xzf search/smooth-colouring/independent/out/cpsat_w.tar.gz`.
  The unpacked files are listed in `search/smooth-colouring/.gitignore`, so they stay local.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `cpsat_w.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `9d43e23a` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=9d43e23a
tar tzf search/smooth-colouring/independent/out/cpsat_w.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/independent/out/cpsat_w.tar.gz 9d43e23a -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. The files are also in the git history
(`git checkout 9d43e23a -- <path>`).
