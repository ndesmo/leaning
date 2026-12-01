# Pruned outputs

The n = 30 control checkpoints `out/t30/` were packed and removed first (issue #180). The 9435
`out/n195_R/task_*.txt` checkpoints, which MIXED_15.md cites and `audit_mixed15.py` (C1) reads one
by one, were packed later into `out/n195_R.tar.gz`; the audit reads every one from the archive.

Later (issue #180, second unit) the remaining logs and outputs were packed into `outputs.tar.gz`
and removed; the section `outputs.tar.gz` at the end lists what was packed and what stays.

### `out/t30/`

- Removed: `search/smooth-colouring/structure/pass17_R_sat/out/t30` (28 files, 2466 bytes).
- What was searched: rsat positive control at n = 30, (p, q, r) = (2, 3, 5), split 1.
- Result: 18 psi(2) orbits: 10 SAT, 8 UNSAT; 10 witnesses `wit_task_<id>.txt` (README control table).
- Rerun:

```
# from this directory
python rsat.py 30 2 3 5 --split 1 --outdir out/t30
```

- Archive: `search/smooth-colouring/structure/pass17_R_sat/out/t30.tar.gz` (SHA-256 of the archive `d9c4aa13ca2f72a5ddd25c1b52ec4da1050aca58bc2a78d7b6d97c67146e65dc`).
- SHA-256 of the removed set (recipe at the end): `7d8cb9ed4af7b283b83df743c0797cb9daf872a383a2c2804e5ba68bcfe7a969`.

### `out/n195_R/`

- Removed: `search/smooth-colouring/structure/pass17_R_sat/out/n195_R` (9435 files `task_<id>.txt`, id = 0..9434, 799777 bytes). The run logs `logs/n195_R_run{1..5}.log` and `logs/n195_R_summary.txt` stay.
- What was searched: rsat (pysat) on Sigma_R at n = 195, (p, q, r) = (3, 5, 13), split 2: orbit representatives for psi(2), then Stab(psi(2)) for psi(3).
- Result: 9435/9435 checkpoints, all UNSAT, no witness; all 18 psi(2) groups complete; max task time 11150 s (MIXED_15.md section 6, check C1).
- Rerun:

```
# from this directory; resumable, so unpack the archive first (from the repository root:
# tar xzf search/smooth-colouring/structure/pass17_R_sat/out/n195_R.tar.gz), or every task is rerun
python rsat.py 195 3 5 13 --split 2 --procs 6 --solver glucose4 --outdir out/n195_R > logs/n195_R_runN.log 2>&1
python summarize.py out/n195_R 195 3 5 13
```

- Archive: `search/smooth-colouring/structure/pass17_R_sat/out/n195_R.tar.gz` (9435 files; SHA-256 of the archive `e0f141d5117cabab2ea66a4f7cc40f3ad369d0e18218747a0194b3aa3fedf021`), built from commit `5005fb30`.
- SHA-256 of the removed set (recipe at the end, with `C=5005fb30`): `656f33578ff095120a5ec2feab3fd1c04025bf05288fe560fcebf0abed647270`.
- How the audit reads it: `audit_mixed15.py` C1 opens the archive with Python's `tarfile` and reads every member in memory, so nothing needs unpacking. Any member that is not a plain `task_<id>.txt` directly in `n195_R/` is reported as unexpected, and any `wit*` member as a witness. Each checkpoint is checked as before (JSON parses, id matches the name, in range and unique, `vals` equal the recomputed task list, result UNSAT), the count must be 9435/9435, and the ids must equal those in the run logs. Its output is the same as when it read the plain files.

## How the hashes were computed

Each removed set is hashed from the committed blobs at commit `2e03b438` (the last commit that holds
the files; `5005fb30` for `out/n195_R/`), so the result does not depend on `core.autocrlf`. From the repository root, in Git Bash:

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

- Removed: 6 files (1357 bytes) under `search/smooth-colouring/structure/pass17_R_sat/`: `logs/` (3 files), `out/` (3 files).
- Kept as plain files in those folders: `logs/count_fix2_30.log`, `logs/count_nosym_30.log`, `logs/count_sym_30.log`, `logs/count_sym_30_needCD.log`, `logs/n195_R_run1.log`, `logs/n195_R_run2.log`, `logs/n195_R_run3.log`, `logs/n195_R_run4.log`, `logs/n195_R_run5.log`, `logs/n195_R_summary.txt` (read by the audits, code, or short summaries) and 2 witness or witness-check files `wit*`.
- What was searched and the result: the runs these logs and outputs belong to, with their results and rerun commands, are described in `README.md`; that text still names the files by their old paths, which `tar xzf` restores.
- Rerun: the commands in `README.md` write these paths again. Commands that read them need the archive unpacked first, from the repository root: `tar xzf search/smooth-colouring/structure/pass17_R_sat/outputs.tar.gz`.
- Archive: `search/smooth-colouring/structure/pass17_R_sat/outputs.tar.gz` (6 files; SHA-256 of the archive `2bb846ff53d80242c5dba72eef4d00061a6b81b86abfb71750b5395f1142e4ac`), built from commit `92383b69`.
- SHA-256 of the removed set (recipe below, with `C=92383b69`): `0710debfd9af568f17027ed50b0c939b2253f7bb99cbf1d5d5dfc76dcb9b24e0`.
- Audits: no audit reads these files; `audit_finite_level.py`, `audit_jalpha.py` and `audit_mixed15.py` give byte-identical output before and after.

## How the hash of `outputs.tar.gz` was computed

The removed set is hashed from the committed blobs at commit `92383b69` (the last commit that holds the
files), taking the file list from the archive, so the result does not depend on `core.autocrlf`.
From the repository root, in Git Bash:

```
C=92383b69
tar tzf search/smooth-colouring/structure/pass17_R_sat/outputs.tar.gz | grep -v '/$' | LC_ALL=C sort \
  | while IFS= read -r f; do echo "$(git cat-file blob "$C:$f" | sha256sum | cut -c1-64)  $f"; done \
  | sha256sum
```

The archive was made with `git -c core.autocrlf=false archive --format=tar.gz -o search/smooth-colouring/structure/pass17_R_sat/outputs.tar.gz 92383b69 -- <files>`
(the files are the members listed by `tar tzf`); a rebuild gave the same SHA-256, so the build is
deterministic. It holds the removed files byte for byte. Unpack it from the repository root with
`tar xzf search/smooth-colouring/structure/pass17_R_sat/outputs.tar.gz`: the paths inside are repository-relative, so the files return to their old places.
The files are also in the git history (`git checkout 92383b69 -- <path>`).
