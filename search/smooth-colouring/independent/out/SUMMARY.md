# Pruned outputs

Witness folders of dfs2/dfs3 were packed into one `.tar.gz` each and removed (issue #180). They are
existence certificates (FOUND colourings checked by `direct_check.py` / `direct_check3.py`), so they
are kept in full inside the archives. Everything `audit_finite_level.py` reads
(`dfs2_n195_p*.txt`, `dfs3_*.log.gz`, `nosym_n195_p3_coverage.txt`, `p8/`, `p9/`) is untouched.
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
