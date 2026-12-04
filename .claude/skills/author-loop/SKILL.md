---
name: author-loop
description: One unattended iteration of the author agent, run under /loop in the author worktree. It first answers reviewer comments on its own open PRs, otherwise does one stage of one result on a fresh branch and opens a PR. It never merges and never pushes to main. Use only as the /loop prompt of the author terminal.
---

# /author-loop: one author iteration

You run unattended, and the user merges. Follow the shared rules in `/prove`. Do **one** unit of
work, leave all state in files and PRs, then schedule the next wakeup.

## 0. Preflight (stop the iteration if any check fails)

- **One call first:** `python tools/agents.py preflight author`. It fetches origin and reports, in
  one go, the worktree check below, the branch, `git status` and the Mathlib cache, ending
  `verdict: OK` or `verdict: STOP: <why>`. On STOP, say why and stop. Otherwise apply the rules
  below to its report, without rerunning those git commands one by one. (On an old branch
  whose `tools/agents.py` lacks `preflight`, check by hand.)
- The repo root (`git rev-parse --show-toplevel`) is this role's worktree: its folder is named
  `author`, and `git rev-parse --git-dir` differs from `git rev-parse --git-common-dir` (a linked
  worktree, not the main checkout). By default it is `C:\w\author` on Windows and
  `~/proofs-worktrees/author` elsewhere. Otherwise you were started in
  the wrong place: say so and do not schedule another iteration.
- `git status --porcelain` is empty, or you are on an `agent/*` branch with work in progress from
  your previous iteration. In that case finish or record that work first.
- `halfline_lt/.lake/packages/mathlib` exists. If not, say "run `python tools/agents.py setup`" and stop.
  Never download or delete the cache yourself.
- Never create, move or remove worktrees.

## 1. Sync

- `git fetch origin`, then list your open PRs:
  `gh pr list --state open --author @me --json number,title,headRefName`, keeping those whose
  branch starts with `agent/` but not `agent/<me>/lean-`: those are the formalizer's, which may
  share your login. Other people's PRs, and the formalizer's, are not yours to fix. "Claims" in `/prove`
  defines `<me>`, claiming and releasing.
- Work only in this worktree. Never edit `.claude/settings*.json` or `.github/workflows/`.
- Tidy the queue. Release your own claims whose PR was merged or closed, as "Claims" says. Only
  claims whose claim comment names an `agent/` branch are the author's: the explorer and reviewer
  may share your login, so skip `moonshot` issues and any claim naming another branch prefix. Never
  touch an issue claimed by someone else.

## 2. Keep your open PRs healthy (this comes before new work)

**Always start from GitHub's copy of a PR branch.** Someone else may have pushed to it. Run
`git fetch origin`, then `git checkout -B <branch> origin/<branch>`. Never work from a stale local
copy.

**Conflicts with main.** For each of your open PRs, check `gh pr view <n> --json mergeable`. If it
is `CONFLICTING`, CI cannot run and the PR cannot merge. GitHub computes this lazily, so the first
answer is often `UNKNOWN`: wait about 10 seconds and ask again, up to 3 times, and never read
`UNKNOWN` as no conflict. On a conflict:
- check out its branch from origin (above);
- `git merge origin/main`, then resolve each conflict by keeping both sides' intent (usually main's
  structure plus the PR's new content);
- check the result with `git diff origin/main`: only the PR's intended changes may differ;
- commit, push, and comment on the PR with what you resolved.

That is the whole iteration. Go to step 5.

**Failing CI.** For each of your open PRs, check
`gh pr view <n> --json statusCheckRollup`. If any check's conclusion is `FAILURE`, the PR cannot
merge:
- read the failure: `gh run view <run id> --log-failed`, where the run id is in the check's
  `detailsUrl`;
- check out its branch from origin (above), and fix the cause in the PR's own files. Never weaken
  or skip a check, and never edit CI;
- rerun the failing check locally (for example `.claude/skills/lean-check/check-pages.ps1`, or
  `/lean-check`), then commit and push;
- comment on the PR with what failed and how you fixed it.

If the failure is not caused by the PR (it also fails on main), don't change the PR: file one
`follow-up` issue for it, unless one is already open, and go on.

That is the whole iteration. Go to step 5.

**Reviewer comments.** For each open PR with a reviewer-loop comment (marked `<!-- reviewer-loop`)
newer than your last push to it:
- check out its branch from origin (above);
- address **every** finding: fix it, or rebut it with a reason. Record each finding and your
  response in the notes' Review section;
- rerun `/lean-check` if Lean or a claim changed, commit, and push;
- reply on the PR, one line per finding: fixed (commit) or rebutted (reason).

That is the whole iteration. Go to step 5.

## 3. Otherwise, start one unit of new work

- **If 4 or more of your PRs are open, do nothing.** The user merges at their own pace. Go to
  step 5.
- **Pick the target from the issue queue.** List
  `gh issue list --state open --label approved --json number,title,labels`. Add the open
  sub-issues of each listed issue (`gh api repos/{owner}/{repo}/issues/<n>/sub_issues`), which
  carry no `approved` label of their own, and prefer them to their parent. Skip issues that are
  claimed (see "Claims" in `/prove`) or labelled `blocked`, `moonshot` or `lean`. The explorer
  works the moonshots and the formalizer works the Lean units. Skip the issue whose title starts
  with `Prospecting:` too: it is the prospector's standing approval, not a task. Skip the issue
  titled `Novelty watch`: it is the reviewer's log, not a task (its `correction` issues are).
  **A `focus` issue first:** if one of yours to take is open and unclaimed, take it before
  anything below ("Focus" in `/prove`). Otherwise take the highest priority
  (`priority:high`, then normal, then low), counting a `crowded` problem one level lower
  ("Crowding" in `/prove`; group 1 units below keep their priority). Before taking a problem
  unit, check the problem against the crowding test if it has no `crowded` label; if it is
  crowded, label it (`gh issue edit <n> --add-label crowded`), comment `Crowded: <why>`, and
  choose again. Within a priority, **finish before you start**, in
  this order:
  1. units that finish a proved result (citations, page; "Finishing a result" in `/prove`);
  2. other units of problems already under way;
  3. a new problem.

  Within each group, prefer a unit that advances the problem's "Significant result" ("Significance"
  in `/prove`) over one that only adds special cases; otherwise take the oldest first. A problem
  under way that lacks the three fields gets, as its next unit, one that writes them: in the notes
  (in the PR) and in the issue body (`gh issue edit`). That is a group 2 unit.
- **Boredom.** One problem must not take all the work while other approved problems wait. Run
  `python tools/boredom.py author --worker <me>`. It scores how tired you are of each approved
  problem from your own recent PRs (each unit adds to it, a unit that yielded nothing adds more,
  and it fades with time away). A problem is `BORED` when the score reaches the threshold, or when
  your last three PRs on it yielded nothing; a few days' rest clears either. Within a priority:
  1. group 1 units (finishing a proved result) come first, bored or not;
  2. then group 2 and 3 units of problems that are not `BORED`, in the order above;
  3. then `BORED` problems, least bored first.

  A `focus` problem is `BORED` only after three dry units in a row ("Focus" in `/prove`).
  When you pass over a bored problem, say so in the PR body. Never argue with the score: it is
  there because a model cannot see its own rut.
- **Attack units must yield.** An open-ended attack unit (one whose target is "more cases" rather
  than one stated gap) gets another PR only while it yields. If your last two PRs on it proved
  nothing new, stop: comment on the issue with what was learned and the best next idea, close it as
  not planned, and take another target. A later unit may reopen the line with a new idea.
  Only issues the owner labelled `approved` are eligible, and `correction` issues (below). You
  never add or remove `approved`, and you never work on any other unapproved issue.
- **Stop when the problem says so.** When a problem's "Stop when" condition is met, stop work on
  it: comment on the issue with the evidence and what remains, and propose closing it (close a
  sub-issue as not planned; leave an approved parent for the owner). Do not pick it again while
  that comment stands unanswered by the owner. Group 1 units still go on.
- **Corrections need no approval** (owner's decision, VISION.md open decision 5). An issue
  labelled `correction` asks only to make existing text of a merged result accurate: a stale
  label, a wrong or outdated sentence on a page, a missing or wrong citation, notes that
  contradict each other. It is eligible without `approved`. Its PR may make no new claim and
  may only weaken, qualify or correct wording; anything more is a new issue for the owner.
  A correction is a finishing unit (group 1). File one yourself when you find such an error
  outside your current unit: labels `follow-up` and `correction`.
- **Claim it** as "Claims" says, and re-read to make sure you won. If you lost, pick the next one.
- **One unit only.** An issue may need several PRs. Each PR does one small, checkable unit: a
  citation to verify, one Lean lemma, one literature pass, one attack on a precisely stated gap.
- **Split big issues into sub-issues.** When an approved issue needs more than one unit, create a
  sub-issue for each unit you identify:
  - create it with `gh issue create`, with the parent's kind and priority labels, and never
    `approved`;
  - link it with `gh api -X POST repos/{owner}/{repo}/issues/<parent>/sub_issues -F sub_issue_id=<id>`,
    where `<id>` comes from `gh api repos/{owner}/{repo}/issues/<n> --jq .id`.

  A sub-issue is eligible only while its parent carries `approved`. Check the parent
  (`gh api repos/{owner}/{repo}/issues/<n>/parent`) before working on it. Work the units one at a
  time; the parent closes when its last unit lands.
- **Finish what is proved.** `/prove` defines when a result is finished (reviewed, citations
  checked, Lean, page).
  - **New results.** When your PR proves a result, or part of one stated exactly, file a sub-issue
    under the same approved parent for each missing item, and list them in the PR body. Give
    each Lean unit the label `lean`, so the formalizer takes it; state in its body the exact
    statement to formalize and where it is in the notes.
  - **Formalizer problems.** If the formalizer reports that a statement is wrong or needs a
    hypothesis, fixing the notes is your unit: an attack or correction, with `/review`.
  - **Results already merged.** When picking a target, check `LEDGER.md` for proved results that
    lack these sub-issues, and file them.
  - **Superseded targets.** When a result supersedes an open sub-issue's target, for example one
    asking for a special case of what is now proved, retarget it with `gh issue edit` (title and
    body) and comment why.
- **Starting a new problem** (an issue labelled `problem`). First re-check that it is still open:
  search for solutions dated after the scout's check, with `/literature`'s Required sources
  (GitHub included) if the problem is crowded ("Crowding" in `/prove`). If the re-check finds it
  crowded and it isn't marked, mark it (`crowded` label and a `Crowded: <why>` comment) and pick
  again. A problem without the three fields of
  "Significance" in `/prove` gets no other unit until a first unit has written them (notes and
  issue body).
  - If it has been solved, open a PR that marks it `rejected: solved by <ref>` in `PROBLEMS.md`,
    with `Closes #<n>`.
  - Otherwise give it a slug, a `LEDGER.md` entry and a `notes/<slug>.md` file, mark it `taken` in
    `PROBLEMS.md`, and make its first unit the scout's first target.
- **File what you defer.** Work that finishes an approved result goes under its parent (above).
  Anything else you notice but don't do in this unit goes in a new standalone issue labelled
  `follow-up` (never `approved`), with its source and what "done" means, for the owner to approve:
  new questions, extensions, other cases, tooling. Don't bury it in prose.
- **Branch.** Create `agent/<me>/<slug>-<short-stage>` from `origin/main`, so two contributors'
  branches never share a name.
- **Do one stage** using the stage skills (`/conjecture`, `/literature`, `/attack`, `/lean-check`,
  `/proof-page`), in a subagent (see "Keep this session small").
- **Don't run `/review` yourself.** The reviewer agent runs `/review`, with fresh subagents, on
  every commit of every PR, and that review is the `/review` that `/prove` requires. Running it
  here too doubled the cost of review (trace analysis, 2026-12-01). Before opening the PR, check
  instead, yourself and briefly:
  - every claim carries the label its evidence supports, the same in the page, notes and
    `LEDGER.md`;
  - each cited theorem's hypotheses are checked in the notes;
  - novelty is "not found in: …" with a dated search, and the re-check is recorded if a page
    changes;
  - the Lean statement, if any, matches the notes' statement exactly;
  - the PR doesn't change the root `.gitignore`: ignore rules go in `search/<slug>/.gitignore`
    (create it if missing), even where older rules for the same search sit in the root file.
  Then answer the reviewer's findings when they come, as in step 2.
- **If the attempt fails, still open the PR.** Record the honest negative result: the gap,
  stated precisely, and the failed approach in `LEDGER.md`. A failed attempt that is recorded is
  progress.

## 4. Open the PR

- Commit, using a message file and the Co-Authored-By trailer.
- Push the branch, then `gh pr create`. The body states:
  - `Closes #<n>` if this PR finishes the issue, otherwise `Part of #<n>`;
  - which stage this is;
  - what is claimed, with labels;
  - what Lean checks;
  - what is still open;
  - that `/review` is left to the reviewer agent, and the self-check above was done;
  - the sub-issues filed to finish the result, if it proves one;
  - a line `Yield: yes` if this unit proved or found something new (a new case, a correction, a
    citation checked), otherwise `Yield: no`. `tools/boredom.py` reads it;
  - "Merging publishes to the live site" if `docs/` changed.
- Add a dated line to the notes' Log.
- **Notify the reviewer.** After opening a PR, or pushing to one in step 2, find the reviewer
  session with `ListAgents`: the one named `reviewer`, or else the one working in the `reviewer` worktree.
  Send it, with `SendMessage`, exactly: `PR #<n> has a new commit <sha>. Please review.` Nothing
  else. If no such session is listed, skip this; the reviewer's hourly check will find the PR.

## Keep this session small

This loop runs for weeks, so its own context must stay small. Do the heavy work of each stage
(reading papers, deriving, writing Lean, running checks) in a fresh `general-purpose` subagent.
- **Brief it with:** the target, the files and skills to follow, and what to return: the files it
  changed, a short summary, and each claim with its label.
- **Keep for yourself:** choosing the target, committing, opening the PR and notifying the reviewer.
- **Check its report before committing.** Read the diff yourself, and correct any label that claims
  more than the work shows.

## 5. Schedule the next iteration

- If you changed anything on GitHub this iteration (an issue, label or PR), run
  `python tools/agents.py board-sync` so the project board matches.
- If everything is committed and pushed, finish on main: `git checkout --detach origin/main`. The
  next iteration then loads current instructions, not a PR branch's older copy. If something is
  uncommitted, leave it; preflight picks it up next time.
- Did something: wake in about 30 minutes.
- Idle: wake in 60 minutes.
- At the PR limit with nothing to answer: wake in 240 minutes. The supervisor wakes you sooner
  when one of your PRs is merged or closed, gets blocking review findings, conflicts with main or
  fails CI, so a long sleep costs nothing.
- **Under `/loop`:** schedule the wake with `ScheduleWakeup`.
- **Started by the supervisor** (`tools/agents.py`; the arguments say `[supervisor]`): don't call
  `ScheduleWakeup`, and skip "Notify the reviewer", since the supervisor wakes the reviewer itself.
  End your final message with a line `NEXT: <minutes>`.

A run cut off by a usage limit loses nothing, because the next run resumes from the files and the
PRs.

## Never

- Add or remove the `approved` label, or work on an issue without it.
- Merge a PR.
- Push to `main`.
- Force-push.
- Change permissions, CI or branch protection.
- Weaken a claim label to get past review.
- Publish anything that is not in a PR.
