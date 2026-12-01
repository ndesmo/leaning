# Pruned outputs

Four large per-task logs and one superseded log of the (c_{x,y}) search were removed from git
(issue #180) without an archive, because a tar.gz of them would exceed 1 MB. They stay local:
`.gitignore` lists them. The final result line of each removed run is in a kept file.

- Removed: 5 files (3079016 bytes) under `search/smooth-colouring/structure/pass14_c22/`, no archive:
  `out/n105_c22_genuine_nosym.log.gz`,
  `out/n195_c22_nosym.log.gz`,
  `out/n195_c22_sym.log`,
  `out/n195_c23.log`,
  `out/n195_c32.log`.
- Kept as plain files: code (`c22.rs`, `brute_c.py`, `check_colouring.py`, `count_controls.sh`);
  `README.md`; `wit/` (witnesses, and `bad_w30.txt`, which MIXED_15.md cites);
  `out/count_controls.out`; the `.out` files (header and final `NONE tasks_done=…` line of each
  run); `out/n195_c22_sym.log2` (the log the README command writes, and the only file with the
  final line of the symmetry-broken (c_{2,2}) run: `NONE tasks_done=3583/3583 complete=true
  nodes~3410871 time=25.8s`); `out/n195_proj*.log` (two small runs that print witnesses).
- What was searched and the result (one `TASK id done` line per task, then the final line):
  - `out/n195_c22_nosym.log.gz`: (c_{2,2}) at n = 195 without symmetry breaking,
    `NONE tasks_done=176088/176088 complete=true nodes~111197592 time=1201.4s` (also in
    `out/n195_c22_nosym.out`).
  - `out/n195_c23.log`: (c_{2,3}), `NONE tasks_done=14533/14533 complete=true nodes~7804893
    time=428.0s` (also in `out/n195_c23.out`).
  - `out/n195_c32.log`: (c_{3,2}), `NONE tasks_done=9133/9133 complete=true nodes~5617893
    time=188.5s` (also in `out/n195_c32.out`).
  - `out/n105_c22_genuine_nosym.log.gz`: genuine (2,2) at n = 105 without symmetry,
    `NONE tasks_done=47880/47880 complete=true nodes~174370056 time=89.1s` (also in
    `out/n105_c22_genuine_nosym.out`).
  - `out/n195_c22_sym.log`: an earlier run of the same symmetry-broken (c_{2,2}) search as the
    kept `n195_c22_sym.log2`, with the same result (`NONE tasks_done=3583/3583`, time=154.2s).
- Rerun (from this directory; build `rustc -O -C target-cpu=native c22.rs -o c22.exe`):
  `./c22.exe 195 3 2 5 2 13 --nosym --time 2400 --log out/n195_c22_nosym.log` (then gzip),
  `./c22.exe 195 3 2 5 3 13 --log out/n195_c23.log`,
  `./c22.exe 195 3 3 5 2 13 --time 900 --log out/n195_c32.log`,
  `./c22.exe 105 3 2 5 2 7 --genuine --nosym --log out/n105_c22_genuine_nosym.log` (then gzip),
  `./c22.exe 195 3 2 5 2 13 --log out/n195_c22_sym.log`. The c23 and n105 commands are
  reconstructed from the log headers, and the `.out` files are presumably the redirected stdout.
  Times are as above, on a shared machine. The NONE results and task counts are deterministic;
  with threads the line order is not.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `57a76da4487725b45684fa5ed253bc3a2565b70f679ca33330a05dd4c9b13f47`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of the removed set was computed

The removed set is hashed from the committed blobs at commit `e9903d0a` (the last commit that holds the
files), so the result does not depend on `core.autocrlf`. Put the paths listed under "Removed" (with
the prefix `search/smooth-colouring/structure/<folder>/`) one per line in `list.txt`, then from the
repository root, in Git Bash:

```
C=e9903d0a
LC_ALL=C sort list.txt | while IFS= read -r f; do
  echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done | sha256sum
```

Each line hashed is `<sha256 of the file>  <repository-relative path>`, sorted bytewise by path.
No archive was made: a tar.gz of these files would exceed the 1 MB per-file limit of
`tools/check_bulk.py`. The files are in the git history; restore them with
`git checkout e9903d0a -- <path>`.
