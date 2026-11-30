# Pruned outputs

The jcnf n = 30 witness directory `out/v30w/` was packed and removed (issue #180). The task lists and
results in `out/v30/`, `out/c105/`, `out/n195/` and all of `logs/` are kept.

### `out/v30w/`

- Removed: `search/smooth-colouring/structure/pass23_jcheck/out/v30w` (332 files, 70546 bytes).
- What was searched: jcnf (CaDiCaL) on every split-2 task of the five alpha at n = 30, an independent check of jdfs.
- Result: 322 SAT witnesses `wit_30_<cfg>_task_<id>.txt`, all PASS `check_j.py` with X = 1000 (`logs/witcheck_v30.log`, kept: 322 PASS), plus per-config `res_*.txt` / `sattasks_*.txt` copies; 0 disagreements with jdfs (`logs/cmp_v30.log`).
- Rerun:

```
# from this directory (README)
# per config: python tasks_from_ck.py $J/v30_$1/ck.txt out/v30/tasks_$1.txt
#   python jcnf.py 30 $2 $3 $4 $5 $6 tasks out/v30/tasks_$1.txt out/v30/res_$1.txt --witdir out/v30w
X=1000 ./checkwits.sh out/v30w
```

- `./checkwits.sh out/v30w` needs the archive unpacked first (`tar xzf` from the repository root).

- Archive: `search/smooth-colouring/structure/pass23_jcheck/out/v30w.tar.gz` (SHA-256 of the archive `ef75d46a47adc027a71d3029067f5610696b314811c9c80350a9ae44d11d3f2a`).
- SHA-256 of the removed set (recipe at the end): `3a2cd499278f12a9401cc4f50e15ec183543488b6e2d5de667d777b2985db120`.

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
