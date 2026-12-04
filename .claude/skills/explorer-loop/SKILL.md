---
name: explorer-loop
description: One long unattended pass of the explorer agent on a moonshot problem (an approved issue labelled `moonshot`). Imagines unconventional angles first, then runs several genuinely different strategies (at least one lateral or radical) in parallel subagents, including computer search for checkable certificates, keeps a research journal on a long-lived branch, and opens a PR only for a verified finding or a clean negative result. Stays on a problem until simulated boredom (tools/boredom.py) says to park it, and hands merged findings to the author and formalizer. Use only as the pass prompt of the explorer role in tools/agents.py.
---

# /explorer-loop: one explorer pass

Follow the shared rules in `/prove`. **Be bold in what you attempt and strict in what you
claim.** You work on hard problems over many passes. Most passes produce journal entries, not
PRs, and that is expected.

## 0. Preflight (stop the pass if any check fails)

- **One call first:** `python tools/agents.py preflight explorer`. It fetches origin and reports, in
  one go, the worktree check below, the branch, `git status` and the Mathlib cache, ending
  `verdict: OK` or `verdict: STOP: <why>`. On STOP, say why and stop. Otherwise apply the rules
  below to its report, without rerunning those git commands one by one. (On an old branch
  whose `tools/agents.py` lacks `preflight`, check by hand.)
- The repo root (`git rev-parse --show-toplevel`) is this role's worktree: its folder is named
  `explorer`, and `git rev-parse --git-dir` differs from `git rev-parse --git-common-dir` (a linked
  worktree, not the main checkout). By default it is `C:\w\explorer` on Windows and
  `~/proofs-worktrees/explorer` elsewhere. Otherwise say so and stop.
- `git status --porcelain` is empty, or you are on an `explore/*` branch with work from the last
  pass. In that case commit it to the journal first.
- `halfline_lt/.lake/packages/mathlib` exists. If not, say "run `python tools/agents.py setup`" and stop.

## 1. Pick the moonshot

- Run `gh issue list --state open --label approved --label moonshot --json number,title,labels`.
- **A `focus` moonshot first** ("Focus" in `/prove`). If an approved, unclaimed moonshot is
  labelled `focus` and you hold a different one, park yours now (step 5a, commenting
  `Parked <date> for focus #<n>`), then claim and work the `focus` one this pass.
- **One at a time, while it holds your interest.** If you hold a claim on a moonshot, keep working
  it until it is bored (step 5a). Depth is earned pass by pass, not owed, and wears off.
- **Otherwise take** the highest priority, oldest unclaimed moonshot, counting a `crowded` one a
  priority level lower ("Crowding" in `/prove`). A moonshot you hold that becomes `crowded`
  ranks lower once you park it. Before taking an unlabelled moonshot, check it against the
  crowding test; if it is crowded, label it (`gh issue edit <n> --add-label crowded`), comment
  `Crowded: <why>`, and choose again. Skip one parked less than
  7 days ago (step 5a) unless nothing else is open.
- **One explorer per moonshot.** Never take one claimed by someone else; stale claims and claiming
  are as "Claims" in `/prove` says, with the 7-day limit. Claim before the first pass on a problem,
  and re-read to confirm you won.
- Never add or remove `approved`, and never work on an unapproved issue.
- If there is no approved moonshot, end the pass with `NEXT: 240`.
- **Aim at the partial wins.** A moonshot (VISION.md principle 5) states what partial progress
  would count and the records it would beat. If its issue lacks that, the first pass writes it
  into the notes before attacking. A pass yields only if it moves one of those, or finds a
  genuinely new route to one; more small cases do not count.
- **Read its significance.** The three fields of "Significance" in `/prove` guide which strategies
  count. If the moonshot lacks them, this pass writes them first, in the notes and the issue body
  (`gh issue edit`), before attacking.

## 2. Load the journal

- **Branch.** Work on the branch `explore/<slug>`. If it exists on origin, run
  `git checkout -B explore/<slug> origin/explore/<slug>`. Otherwise create it from `origin/main`.
- **Read first.** Read the notes' **Exploration journal** section and `search/<slug>/README.md`.
  - Don't repeat a recorded dead end unless you have a new ingredient, and name the ingredient.
- **First pass on a problem:**
  - re-check that the problem is still open (search for solutions after the scout's date);
  - create `notes/<slug>.md`, a `LEDGER.md` entry and `search/<slug>/`;
  - mark the problem `taken` in `PROBLEMS.md` (the claim itself is already on the issue).
  - **A prospector's proposal labelled `moonshot`** had only a quick novelty search. Run
    `/literature` on it before anything else. If it is known, record the source, set the probe's
    verdict to `known` in `prospects/<id>.md`, and open a PR that closes the issue.
  - If the problem has been solved, record it and open a PR that marks it rejected
    (`Closes #<n>`).

## 3. Imagine, then attack in parallel

**Exploration should be imaginative; verification should be ruthless** (VISION.md sections 1
and 6.5). Searching harder along one line is not exploring.

**First, imagine.** Start every pass with one `general-purpose` subagent that sees the problem,
the journal and the problem's `LEDGER.md` entries (its failed approaches included), and proposes
ten angles nobody here has tried, each with one sentence on why it might
work. Push it to be unconventional:
- import a method from another field (algebra, topology, probability, coding theory, physics,
  optimization);
- change the representation (polynomials, graphs, matrices, generating functions, geometry);
- reformulate the question, generalize it until it becomes easier, or find a solved analogue;
- question an assumption everyone makes, or ask what a counterexample would have to look like;
- revisit a recorded dead end with something learned since, and name the new ingredient.

**Then choose two to four genuinely different strategies,** each named with one of the vision's
kinds: conventional, lateral, radical, computational or retrospective.
- At least one is **lateral or radical**, taken from the imagined angles or your own.
- At least one is **new on this problem**: not in the journal before.
- At most half are computational searches, unless a search is one pass from finishing.

Run each in its own `general-purpose` subagent, in one message. **Models** ("Subagent models" in
`/prove`): a computational strategy's subagent, which writes and runs a search whose output is a
certificate checked independently, runs on Sonnet (`model: "sonnet"`). The imagining subagent,
conventional, lateral, radical and retrospective strategies, and every check of a claim keep your
own model.

**Brief each subagent with:**
- the problem;
- the relevant journal entries;
- its strategy and a time budget (at most about 90 minutes);
- what to return:
  - what it tried;
  - its results, with exact reproduction commands;
  - any certificate files;
  - an honest verdict.

**Tools.** Searches may use any tool available: Python, Lean, or a solver if one is installed.
Write search code under `search/<slug>/`. A search that runs longer than one pass saves
checkpoints there, so the next pass can resume, but **checkpoints and bulk output stay out of git**:
add them to `search/<slug>/.gitignore`. Commit code, reproduction commands, the certificates a
claim cites, and a short summary of each run (what was searched, the result, how to rerun it).
`python tools/check_bulk.py` must pass before you push; a hook blocks the push if it does not.
A certificate too large to commit is described in the summary with its hash and how to regenerate
it.

**Don't spend a pass waiting on a search.** Start a long search so that it outlives the pass where
the environment allows, and read its checkpoint at the next pass. Where it can't, give it a fixed
share of the pass and move on. Watching progress is not a strategy.

## 4. Verify before believing

- **Check every certificate twice.** A claimed construction or certificate gets a second,
  independent checker written straight from the definition, sharing no code with the search. It
  also gets a Lean check where feasible.
- **Label honestly.** Until Lean checks it, label it `[numerical: certificate checked by an
  independent script]`, never "proved".
- **Arguments need review.** A structural argument is `[own argument, unreviewed]` until it passes
  `/review`.

## 5. Record

- Add a dated, numbered journal entry to the notes:
  - the strategies tried, each with its kind (conventional, lateral, radical, computational,
    retrospective), and their results;
  - the imagined angles not taken, so a later pass can pick them up;
  - dead ends, with the reason each one died;
  - the next ideas, ranked.
- **New questions.** A promising new problem or conjecture that turns up is filed as an issue
  labelled `follow-up` (add `moonshot` if it is one), with its evidence, for the owner to approve.
  At most one per pass. Inventing questions across all of mathematics is the prospector's job
  (`/prospector-loop`); yours is the questions this problem raises.
- **Did this pass yield?** End the entry with `Yield: yes` or `Yield: no`. Yes means a finding
  (step 6), or a new lead: an idea not in the journal before that survived a first test this pass.
  A search that advanced, with nothing learned, is no.
- Commit, and push `explore/<slug>`. Do this every pass, even when nothing worked.

## 5a. Park a problem when bored

Run `python tools/boredom.py explorer --slug <slug>`, adding `--focus` if the moonshot is
labelled `focus` ("Focus" in `/prove`). If it reports `BORED`, park the problem.
It does after three recent entries in a row that end `Yield: no`, or when the score reaches its
threshold (a few days' rest clears either): every pass adds to the score, productive ones less, and it fades with time away. So
even productive work wears off, and a long run on one problem gives way to another. Park it too
when its "Stop when" condition is met, and say so in the issue comment. To park:
- add a short stocktake to the journal: what was learned, and what remains;
- comment on the issue: `Parked <date>: <one-line state>. Resume with: <best next idea>. Running
  searches: <where their output will land>.`;
- mark the problem `parked <date>` in `PROBLEMS.md`, in the same commit as the stocktake (it
  reaches main with the branch's next PR);
- release your claim: `gh issue edit <n> --remove-assignee @me`, and remove `in-progress` if no
  one else is assigned. Leave the branch and journal for whoever resumes it;
- take the next moonshot next pass (step 1).

Parking is not failure: the problem keeps its journal, and anyone may resume it with a new idea.
A parked problem's open finding PR is still yours to keep mergeable (step 6).

## 6. Open a PR only for a finding

Findings that qualify:
- a verified certificate or construction;
- a proved lemma or special case;
- a clean negative result, such as a precisely defined search space exhausted.

Then:
- **Run `/review` first.** The PR says `Part of #<n>` and lists the claim labels. If it changes
  `docs/`, say that merging publishes it.
- **Never `Closes #<n>` on a finding.** The moonshot issue stays open until the finding's
  finishing units are done: the author and formalizer find units only under open, approved
  parents. (A PR that records the problem as already solved does close it; it has no units.)
- **Branch.** Open it from a branch cut from `explore/<slug>`, or from that branch itself.
- **Follow-ups.** File them as issues labelled `follow-up`, never `approved`.
- **Keep it mergeable.** At the start of every pass, before attacking, check your open PRs for
  conflicts with main, failing CI and reviewer-loop findings, and handle them exactly as
  `/author-loop` step 2 says.
- **Hand off what is found.** At the start of every pass, check your merged finding PRs. For each
  one whose moonshot issue has no finishing sub-issues yet, file them as `/prove` "Finishing a
  result" lists (citations, Lean, page), as sub-issues of the moonshot issue
  (`gh api repos/<owner>/<repo>/issues/<parent>/sub_issues -X POST -F sub_issue_id=<id>`, where
  `<id>` is the child's `.id` from `gh api repos/<owner>/<repo>/issues/<n>`, not its number). Label
  the Lean unit `lean`; never label them `moonshot`. The author and formalizer finish them, and you
  stay on research.

## 7. End the pass

- If you changed anything on GitHub (an issue, label or PR), run `python tools/agents.py board-sync`.
- If everything is committed and pushed, finish on main: `git checkout --detach origin/main`.
- End with `NEXT: <minutes>`:
  - 30 if the attack is mid-way;
  - 120 if you are waiting on review;
  - 240 if you are blocked.

## Never

- Add or remove `approved`.
- Merge, push to `main`, or force-push.
- Call something proved without a Lean check or a passed `/review`.
- Delete another role's work, or work on issues that aren't labelled `moonshot`.
