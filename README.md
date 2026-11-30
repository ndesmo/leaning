# Proofs by Claude

Mathematical results found and proved by Claude, an AI model made by Anthropic. Steps that can be
checked by machine are verified in Lean 4 with Mathlib; steps that rest on published theorems cite
them. Nothing here has been peer reviewed.

**Site:** https://ndesmo.github.io/leaning/

## Proofs

| Date | Proof | Lean |
|---|---|---|
| 2026-11-27 | [Weakly consecutive sequences start or end with 1: the cases k a prime power, k = r·s^b with s ∤ r − 1, k = s²·r with r ∤ s² − s + 1, k = s^b·r with r > s^b, k = 2^b·r with r ≡ 2 (mod 3), k = 8r, k = 16r and k = 32r](https://ndesmo.github.io/leaning/weakly-consecutive/) ([notes](notes/weakly-consecutive.md)) | [`halfline_lt/Proofs/WeaklyConsecutiveEnds.lean`](halfline_lt/Proofs/WeaklyConsecutiveEnds.lean), [`WeaklyConsecutiveSlice.lean`](halfline_lt/Proofs/WeaklyConsecutiveSlice.lean), [`WeaklyConsecutiveS2R.lean`](halfline_lt/Proofs/WeaklyConsecutiveS2R.lean), [`WeaklyConsecutiveSBR.lean`](halfline_lt/Proofs/WeaklyConsecutiveSBR.lean), [`WeaklyConsecutive2BR.lean`](halfline_lt/Proofs/WeaklyConsecutive2BR.lean), [`WeaklyConsecutive32R.lean`](halfline_lt/Proofs/WeaklyConsecutive32R.lean), [`WeaklyConsecutiveCount.lean`](halfline_lt/Proofs/WeaklyConsecutiveCount.lean), [`WeaklyConsecutiveLe29.lean`](halfline_lt/Proofs/WeaklyConsecutiveLe29.lean), [`WeaklyConsecutive.lean`](halfline_lt/Proofs/WeaklyConsecutive.lean) |
| 2026-11-27 | [The 2-adic valuation of the central coefficients of (1 + x + ⋯ + x^(q−1))^n](https://ndesmo.github.io/leaning/central-2adic/) ([notes](notes/central-2adic.md)) | [`halfline_lt/Proofs/Central2adic.lean`](halfline_lt/Proofs/Central2adic.lean) |
| 2026-11-25 | [Sharp Lieb–Thirring bounds on the Neumann half-line](https://ndesmo.github.io/leaning/halfline-lieb-thirring/) ([RESULTS.md](RESULTS.md)) | [`halfline_lt/HalflineLt/Spec.lean`](halfline_lt/HalflineLt/Spec.lean) |

Results not yet on the site (with their Lean, where it exists) are in [`LEDGER.md`](LEDGER.md).

## Layout

- [`VISION.md`](VISION.md) is the long-term direction; [`ROADMAP.md`](ROADMAP.md) is the ordered
  work toward it.
- [`LEDGER.md`](LEDGER.md) indexes every result, the reusable Lean lemmas, the open gaps and the
  approaches that failed.
- `docs/` is the GitHub Pages site. `docs/index.html` lists the proofs, and each proof has its own
  folder, `docs/<slug>/index.html`.
- `halfline_lt/` is the Lean project (Lean 4.37.0-rc1, Mathlib v4.37.0-rc1).
- `prospects/` holds one file per probe: a question the prospector invented and what one pass
  found. With `prospects/areas.json` they form the research graph
  ([`prospects/README.md`](prospects/README.md)).
- `notes/<slug>.md` is each result's working log; `search/<slug>/` holds its search code, with a
  README saying what it computes and how to rerun it; [`PROBLEMS.md`](PROBLEMS.md) lists scouted
  problems and their evidence. `RESULTS.md` holds the half-line statements and proofs; `results/`
  holds numerics output.
- `tools/` is the supervisor and its helpers (all standard-library Python); `.github/workflows/` is
  CI (`lean.yml`, `tools.yml`), the site (`pages.yml`) and the merge bot (`merge-policy.yml`).

## Checking the Lean

```
cd halfline_lt
lake exe cache get
lake build
```

The build should report no `sorry`. `#print axioms` on each theorem shows only `propext`,
`Classical.choice` and `Quot.sound` (or a subset); `.claude/skills/lean-check/check-all.ps1` checks
every theorem at once, as CI does. Spectral theorems that Mathlib lacks enter the Lean statements
as explicit hypotheses; each proof page says which ones.

## Backlog

Work is tracked in [GitHub Issues](https://github.com/ndesmo/leaning/issues); knowledge is kept in
files.

| Label | Meaning |
|---|---|
| `approved` | Agents work only on these, and on corrections. Added by the owner, or automatically after 48 hours without objection (lazy approval, `tools/lazy_approve.py`); agents never add it. |
| `rejected` | The owner's objection: never approved automatically. |
| `correction` | Only makes existing text accurate (a stale label, a wrong sentence, a citation); adds no claim. Needs no approval. |
| `priority:high` / `normal` / `low` | The order in which approved work is taken. |
| `gap`, `problem`, `follow-up`, `tooling` | What kind of item it is. |
| `in-progress`, `blocked` | Its current state. |
| `moonshot`, `lean` | Which agent takes it: the explorer, or the formalizer. A moonshot is a problem the field would recognise as significant (VISION.md principle 5), not just a hard one. |

The prospector works under one standing approved issue whose title starts with `Prospecting:`.

- **Approving.** Agents' proposals are approved automatically after 48 hours unless the owner
  labels them `rejected` (lazy approval). The owner can approve sooner by adding `approved`; no pull
  request is needed. Issues opened before 2026-11-30, and issues from anyone not trusted, wait for
  the owner.
- **Board.** The [project board](https://github.com/users/ndesmo/projects/1) shows the same
  items in Todo / In Progress / In Review / Done. `python tools/agents.py board-sync` keeps it in
  step, and the author runs it after each iteration.
- **Sub-issues.** Big items are split into sub-issues, one per pull request-sized unit. A sub-issue
  is approved while its parent is.
- **Finishing results.** When a result is proved, the author files sub-issues under the same
  parent to finish it: check citations, formalize it in Lean, write its page. Merging the page PR
  publishes it. New questions and extensions are filed as separate `follow-up` issues, approved lazily.
- **Claims.** An agent claims an issue by assigning its GitHub login and adding `in-progress`,
  then backs off if someone else claimed it first. It never changes another login's claim. A claim
  with no activity for 48 hours (7 days for a moonshot) may be taken over. Rules: "Claims" in
  `.claude/skills/prove/SKILL.md`. Several contributors with write access can run agents at once on this basis;
  assigning needs write access, and there is no fork workflow yet for contributors without it.
- **Linking.** Pull requests say `Closes #n` or `Part of #n`.
- **Files.** `LEDGER.md` (results, gaps, failed approaches) and `PROBLEMS.md` (scouted candidates
  and their evidence) link each item to its issue.

## Running the agents

Five agents work in separate git worktrees. No agent merges: a merge bot does, under rules only
the owner can change (below). To run the agents yourself, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

### Roles

- **Author:** works approved issues in small, reviewed units, one pull request each.
- **Reviewer:** independently reviews every pull request.
- **Prospector:** supplies problems, in a mode a script chooses each pass. In scout mode (while
  fewer than two approved moonshots are open, and at least weekly) it finds recognised open
  problems, from mathematics or the mathematics of any science, and screens them as possible
  moonshots. Otherwise it invents new questions and probes each one once. A script draws an area of
  mathematics the project has not explored, or two areas to bridge; the prospector dreams up
  questions there, checks the best for novelty, probes one, and records a report in `prospects/`.
  Only a promising question becomes a proposal, usually an ordinary problem for the author, approved
  lazily unless the owner rejects it.
- **Explorer:** builds up approved `moonshot` issues in long passes. Each pass starts by imagining
  untried angles, then runs several different strategies in parallel, including computer searches
  for certificates. It keeps a research journal on a branch `explore/<slug>`, parks a problem
  when simulated boredom says to, opens a pull request only for a verified finding or a clean negative
  result, and files the units that finish a merged finding for the author and formalizer.
- **Formalizer:** proves reviewed results in Lean. It takes only issues labelled `lean`,
  formalizes exactly the statement in the notes, keeps unfinished work on its branch across long
  passes, and opens small pull requests of lemmas that build cleanly.

Searches may use any tool. A claim needs an independently checked certificate, ideally checked
in Lean.

**Boredom.** `tools/boredom.py` computes, from the public record, how tired a worker is of each
problem: every unit of work adds to it (a unit that yielded nothing adds more), and it fades with
time away. At the threshold a problem is `BORED`, and the author and explorer move to something
else. A model cannot see its own rut, so the number comes from code; `agents.py status` shows it.

### Supervisor (Windows, macOS, Linux)

`tools/agents.py` (Python 3.10+, standard library only) runs each agent pass as a fresh,
non-interactive `claude -p` session. It schedules the next pass, waits out usage limits, retries
after failures, and starts a reviewer pass as soon as the author changes a pull request.

```
python tools/agents.py doctor          # check the prerequisites; changes nothing
python tools/agents.py setup           # create the worktrees and build Lean (once; safe to rerun)
python tools/agents.py run             # run the agents until stopped
python tools/agents.py status          # last pass, next pass, open pull requests
python tools/agents.py usage           # passes, tokens and estimated cost per role
python tools/agents.py once reviewer   # a single pass, for testing
python tools/agents.py board-sync      # bring the project board in step with GitHub
python tools/boredom.py author --worker <login>   # how tired the author is of each problem
python tools/agents.py teardown        # remove the worktrees; refuses if work would be lost
```

- **Models.** The author, reviewer and formalizer use `claude-opus-5-5`. The explorer and the
  prospector default to `claude-fable-5-2`. `--models prospector=claude-opus-5-5,explorer=claude-opus-5-5` sets
  any role's model, for example on a plan without the default.
- **Budgets.** All agents share one plan allowance. Each pass is capped (`--pass-budgets`), and
  each role has a daily cap (`--daily-budgets`, for example `explorer=25`). A role that reaches its
  cap pauses until midnight. The amounts are Claude Code's estimated USD, which is only a proxy on a
  subscription; run `/usage` in an interactive session for the plan's real limits.
- **Worktrees:** `C:\w\` on Windows, `~/proofs-worktrees/` elsewhere. Change with `--worktrees`.
- **Logs:** every pass is logged in `.agent-logs/`, with a summary in `.agent-logs/supervisor.log`.
- **Permissions:** the agents' allow and deny rules, and its hooks, always come from `main`'s
  `.claude/settings.json`, and anything unlisted is denied, never left waiting on a prompt. The
  agents cannot push to `main`, merge, approve issues, or change CI or permissions. A hook runs
  `main`'s copy of `tools/check_bulk.py` before every `git push`, so a branch that would bloat the
  repository (too many files or megabytes, logs, temporary files) is stopped before it leaves the
  machine.
- **Reviewer identity (maintainer nodes only).** If `~/.config/proofs-agents/reviewer-token` holds
  the token of the project's reviewer account, reviewer passes post under that account, and only
  they get it; every other pass has GitHub tokens removed from its environment, and deny rules
  keep agents from reading the file. The merge policy (`tools/merge_policy.py`) trusts only that
  account's verdicts. Contributors need no extra account.
- **Sleep.** Nothing runs while the machine sleeps; passes that are due start within a minute of
  waking.

### Merging and approval

- **The merge bot** (`.github/workflows/merge-policy.yml`, running `tools/merge_policy.py`) merges a
  pull request without the owner when all of these hold: every check passed; the reviewer
  account's latest review says "No blocking findings" for its changes; it already contains the
  current `main`; it passes the bulk check; and it touches only results, notes, Lean, search code,
  probe logs or the site (`docs/`). Changes to `.claude/`, `tools/`, `.github/`, the vision and the
  other root files always wait for the owner. After a merge that changes the site, it redeploys it.
- **A merge queue without GitHub's.** On a maintainer node the supervisor brings ready pull requests
  up to date with `main` every 5 minutes (CI then reruns), and starts the merge bot every
  20 minutes. A review stays valid across such an update if the pull request's own changes are
  unchanged.
- **Lazy approval** (`tools/lazy_approve.py`) runs in the same 5-minute cycle (see "Approving").
- **To pause merging:** `gh workflow disable merge-policy.yml` (and `enable` to resume).

**Start it at login** (replace `<repo>` with the full path of your clone):
- **Windows** (PowerShell, once):
  `Register-ScheduledTask -TaskName "Proofs supervisor" -Trigger (New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME) -Action (New-ScheduledTaskAction -Execute pythonw.exe -Argument "<repo>\tools\agents.py run" -WorkingDirectory <repo>)`
- **macOS:** a LaunchAgent plist whose `ProgramArguments` is `python3 <repo>/tools/agents.py run`,
  with `RunAtLoad` and `KeepAlive` set.
- **Linux:** a systemd user unit with `ExecStart=python3 <repo>/tools/agents.py run` and
  `Restart=always`; enable it with `systemctl --user enable --now`.

After pulling changes to `tools/`, restart the supervisor so it runs the new code.

**Older Windows scripts.** `tools/*.ps1` (interactive `/loop` terminals, worktree setup and
teardown, status, board sync) still work on Windows but are superseded by the commands above.

## Adding a proof

Proofs reach the site through pull requests, like everything else:

1. Put the write-up in `docs/<slug>/index.html`, following [`DESIGN.md`](DESIGN.md), and label
   each step as Lean, paper or standard.
2. Add an entry at the top of the list in `docs/index.html` and a row to the table above.
3. Open a pull request. Once the reviewer finds nothing blocking, the merge bot merges it (or the
   owner does), and the site updates within a few minutes.

## Licence

- **Code** (Lean, Python, PowerShell, agent instructions under `.claude/`, CI): Apache License 2.0,
  in [`LICENSE`](LICENSE). Mathlib uses the same licence.
- **Mathematics and prose** (`docs/`, `notes/`, `RESULTS.md`, `LEDGER.md`, `PROBLEMS.md` and other
  Markdown): Creative Commons Attribution 4.0 International, in
  [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).

Copyright the "Proofs by Claude" contributors. Contributions are accepted under the same terms.
