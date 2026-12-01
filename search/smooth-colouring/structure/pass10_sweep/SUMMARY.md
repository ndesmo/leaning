# Pruned outputs

Bulky checkpoints and sample streams of the pass-10 sweep, and the pass-11 checkpoints of finished
cases, were removed from git (issue #180) without an archive, because a tar.gz of them would exceed
1 MB. They stay local: `.gitignore` lists them. Every number in `README.md` and in the notes is still
in a kept file, as listed below.

- Removed: 33 files (17871275 bytes) under `search/smooth-colouring/structure/pass10_sweep/`, no archive:
  `ck/exh_44_11.ck`,
  `ck/exh_44_2.ck`,
  `ck/exh_45_3.ck`,
  `ck/exh_45_5.ck`,
  `ck/exh_46_2.ck`,
  `ck/exh_46_23.ck`,
  `ck/exh_48_2.ck`,
  `ck/exh_48_3.ck`,
  `ck/exh_49_7.ck`,
  `ck/exh_50_2.ck`,
  `ck/exh_50_5.ck`,
  `ck/exh_51_17.ck`,
  `ck/exh_51_3.ck`,
  `ck/exh_52_13.ck`,
  `ck/exh_52_2.ck`,
  `ck/exh_54_3.ck`,
  `ck/exh_55_11.ck`,
  `ck/exh_55_5.ck`,
  `ck/exh_56_2.ck`,
  `ck/exh_56_7.ck`,
  `ck/exh_57_19.ck`,
  `ck/exh_57_3.ck`,
  `ck/exh_58_29.ck`,
  `ck/exh_60_5.ck`,
  `ck/stderr.txt`,
  `n195/rand_p13.txt`,
  `n195/stderr.txt`,
  `n195/trand_p5.txt`,
  `out_pass11/ck/exh_60_5.ck`,
  `out_pass11/ck/exh_62_31.ck`,
  `out_pass11/ck/exh_69_23.ck`,
  `out_pass11/ck/exh_74_37.ck`,
  `out_pass11/ck/stderr.txt`.
- Kept as plain files: code (`lems.rs`, `mk_samples.py`, `tiny_check.py`, `sweep.sh`, `run195.sh`,
  `out_pass11/drive.sh`); `README.md`; `sweep_out.txt` and `out_pass11/sweep_out.txt` (the summary
  line of every (n, p) run, the source of the sweep table); `ck/exh_54_2.ck`, `ck/exh_58_2.ck`,
  `ck/exh_60_2.ck` (the 2038 S′ violators, which the notes and `../pass11_f/` cite and read);
  `ck/exh_60_3.ck` (the partial (60, 3) run the table cites); `cex_T54_p2*.json`, `xc_*.json`,
  `viol_*_samples.json` (the counterexample and the cross-check samples); `n195/summary.txt`,
  `n195/rand_p5.txt`, `n195/trand_p13.txt` (the p = 5 rand and p = 13 trand runs were killed early,
  so their counts, 5778 samples and 1711 hits, exist only in these files); `out_pass11/RESUME.txt`
  and the six partial pass-11 checkpoints `out_pass11/ck/exh_{60_3,63_7,65_13,66_11,77_11,78_13}.ck`,
  which a resume needs.
- What was searched and the result:
  - `ck/exh_<n>_<p>.ck` (24 files): `lems exh` checkpoints (one `T` line per finished task, one `S`
    line per solution with e = log_p exp Γ_p > 0) of the 23 complete cases in `sweep_out.txt`
    other than (54, 2), (58, 2) and (60, 2), plus a partial pass-10 start of (60, 5), which pass 11
    then completed. The totals of the 23 are their lines in `sweep_out.txt`: all `COMPLETE`, 0
    violations. `ck/stderr.txt` repeats the 2038 `VIOLATION` lines, which are the `S` lines with
    e > 0 of the three kept p = 2 checkpoints.
  - `out_pass11/ck/exh_{60_5,62_31,69_23,74_37}.ck` and `out_pass11/ck/stderr.txt`: the four
    pass-11 cases that finished, all `COMPLETE` with 0 violations (summary lines in
    `out_pass11/sweep_out.txt`).
  - `n195/rand_p13.txt`: the 99952 samples of `lems rand 195 13 …`; its result line,
    `samples=99952 histogram={0: 99952}`, is in `n195/summary.txt`. `n195/trand_p5.txt` is a
    trand p = 5 stream that no text reports on. `n195/stderr.txt` was empty.
- Rerun (from this directory, Git Bash; build `rustc -O -C target-cpu=native lems.rs -o lems.exe`):
  `sh sweep.sh 44 60` (resumable; it rewrites `ck/exh_<n>_<p>.ck` and appends to `sweep_out.txt`);
  for pass 11, from `out_pass11/`, `./lems.exe exh N P 20 ck/exh_N_P.ck 4` (see `RESUME.txt`);
  `./lems.exe rand 195 13 100000 11 200000 6 n195/rand_p13.txt` and
  `./lems.exe trand 195 5 3000 12 200000 6 n195/trand_p5.txt` (from `run195.sh`). The exhaustive
  runs are deterministic in content, but threads finish tasks in any order, so the bytes differ.
  In rand/trand each restart is seeded from its index, but threads, the node cap and the early
  kill make the output not byte-reproducible. No run times were recorded.
- SHA-256 of the removed set (recipe below, with `C=e9903d0a`): `7518b8a6bfa51e183ae1d5a2af492d7062d3428b4d9ab3ecf79dac700b1ac10c`.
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
