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

### Console output of the sweep and of the n = 205 runs

- Removed: 4 files (11683 bytes), no archive: `search/smooth-colouring/structure/pass12_pern/` +
  `L1_205_41.out`,
  `L1_205_5.out`,
  `phaseA.stdout`,
  `phaseB.stdout`.
- What they held, and where it still is:
  - `phaseA.stdout` (2 lines) and `phaseB.stdout` (298 lines): the `SUMMARY n=... min=...` lines
    that `pern.py` prints. Every line is also in `phaseA.txt` / `phaseB.txt` (kept), which
    `pern.py` writes as well.
  - `L1_205_5.out`: the stdout of the `dfs3.exe 205 5 --level 1` run. Its final line
    (`dfs3 level=1 n=205 p=5 K=41 ... result=NONE sols_small=0 nodes=981725 tasks_done=621/621 secs=145.17`)
    is the last line of `L1_205_5.log` (kept), whose `START` line also gives `split=2 tasks=621
    threads=9` and the variable order; `resume: skipping 0 tasks already done` is implied by the
    fresh run. The one other line was the setup line, quoted here:
    `level=1 n=205 p=5 K=41 |G|=1025 small=26 large=20 |S|=185 constraints=8965 (unary 40) |Gamma|=800 order=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 37, 47, 43, 67, 61, 59, 53, 101, 97, 89, 83, 79, 73, 71]`.
  - `L1_205_41.out`: empty (the run was killed during setup; `COMMANDS.txt` records this).
- Rerun (from this directory, commands from `COMMANDS.txt`): `python pern.py phaseB.txt 3 3 120 range:4:194`
  and `python pern.py phaseA.txt 2 6 180 205 217 ...` print the `SUMMARY` lines;
  `../../independent/dfs3.exe 205 5 --level 1 --threads 9 --split 2 --log L1_205_5.log --out w/w_205_5_L1.json`
  prints the `.out` lines. The redirections of stdout into these files were not recorded; they
  are inferred from the file contents. The output is not byte-reproducible: it contains wall-clock
  `secs=`, the sweep used per-run timeouts, and `phaseA` was stopped by hand.
- SHA-256 of the removed set (recipe below, with `C=53ff0a63`): `23009d4a11e038092da1aa5c8bc496aac53ad422820c9cbb4a1007d4054be341`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and
  `audit_mixed15.py` give byte-identical output before and after.

The hash of this set uses the recipe above with `C=53ff0a63` (the last commit that holds the files)
and, in place of `git ls-tree ...`, the four paths listed under "Removed" (repository-relative),
one per line, sorted with `LC_ALL=C sort`.
