# Roadmap

Ordered work toward [`VISION.md`](VISION.md). This file changes as work lands; the vision changes
rarely.

**Status:** a proposal for the owner's review (2026-11-28). Nothing below has started unless marked.
Each item becomes a `tooling` issue when the owner approves it, and goes through a PR like
everything else.

## How this file and the project board work together

- **This file is the plan.** It holds the order, the dependencies, the reasons and each item's
  "done when". It carries no status, and it changes only through reviewed PRs.
- **The [project board](https://github.com/users/ndesmo/projects/1) is the status.** It is the
  same board the research issues use; there is no second board.
- **An approved item becomes an issue** labelled `tooling`, titled with its number here, for
  example "Roadmap 1.2: Auditor". The board's "Phase" field groups them, and
  `python tools/agents.py board-sync` keeps the board in step.
- **A finished item** is marked done here, or removed, by a PR.

## Sequencing principles

- **A credible mathematics factory comes first.** Broad expansion waits until the factory produces
  and maintains results with little owner time, and at least one result has been confirmed from
  outside the project (vision section 1).
- **Outside confirmation leads.** It is the only test of a discovery, so 0.6 comes first in
  Phase 0, and its answer steers which problems get the most work.
- **Significance before volume, few rules, measured owner time** (vision principles 5, 12, 14):
  items 0.10 to 0.12; learning into the repository (principle 15): 0.13.
- **Fix the owner bottleneck first, safely.** The owner approves and merges everything today, so
  the first phase after hardening is merging without the owner, with its safety net (reviewer
  rules, auditor, corrections) built before the merging itself.
- **Open to the public last among the foundations.** Participation opens only once merging is safe,
  tasks are structured, memory can take many writers, and volunteers' machines are protected.
- **Each item names its dependencies and a "done when".** Items with no dependencies can run in
  parallel.
- **Prefer extending what exists** (section 3 of the vision) over new parts.

## Phase 0: Harden the existing factory (now)

Small changes that remove today's sources of manual fixes, and two checks the rest depends on.
"Owner" marks items only the owner can do (CI files, repository settings, outside enquiries).
**Order:** 0.6 first; then 0.1 and the memory split (2.2, brought forward because shared files
cause most merge conflicts); then the rest.

| Item | What | Depends on | Done when |
|---|---|---|---|
| 0.1 Merge queue (owner) | Enable GitHub's merge queue on `main`, with the `lean` check required; add the `merge_group` trigger to the CI workflow | — | Two green PRs can no longer break `main` together |
| 0.2 Popup index without churn (owner) | Build `lean-index.json` during deployment instead of committing it, by deploying Pages from an Actions workflow | — | **Done** (#156, #157): the Pages workflow builds the index |
| 0.3 Supervisor without console windows | PR #131 | — | Merged; supervisor restarted |
| 0.4 Usage pacing | Record per-role spending against the weekly allowance for a week; set default caps from the data | — | Defaults in `tools/agents.py` come from a measured week |
| 0.5 Plan terms (owner) | Check whether personal AI plans may run unattended agents continuously and contribute to a shared project; record the answer and its date in the vision | — | The participation model in vision 6.2 is confirmed or changed |
| 0.6 Baseline and outside confirmation (outreach: owner) | Add the honest baseline to the site's front page; choose one existing result and seek outside confirmation; the agents prepare the material, and the owner makes the contact (for example the problem's authors, or a Mathlib PR for a reusable lemma) | — | One result has an outside verdict, whichever way it goes |
| 0.7 Point `/scout` at the vision | One line in the skill | Vision merged | `/scout` reads the vision's principles and section 7 |
| 0.8 Test the supervisor on every system (owner) | Run `tools/test_agents.py` in CI on Windows, macOS and Linux (a matrix job; owner-only workflow file), and have one `doctor` + `setup` + `once` run done by hand on macOS or Linux | — | The tests pass on all three, and the setup run is recorded |
| 0.9 Probe check in CI (owner) | Run `python tools/research_graph.py check` and the `tools/` tests in CI (owner-only workflow file). Until then the reviewer runs the check on every probe log | — | A probe file with a bad header fails CI |
| 0.10 Significance in target selection | A light form of 4.1, before results exist: every problem's notes and issue state why its answer would matter, what would count as a significant result, and when to stop. `/scout`, the author, the explorer and the prospector's proposals use it when choosing; a problem without it is not started | — | Every approved problem has the fields, and the skills read them |
| 0.11 Rule audit | Prune `.claude/skills/`: remove contradictions, merge duplicates, shorten. Set a size budget (words per skill and in total, from the audited size) and a test that fails when a skill exceeds it. Prune only with 0.13's cases passing before and after | 0.13 | The skills are within budget, and the test runs in `tools/` tests |
| 0.12 Factory metrics | `agents.py usage` also reports merged results per estimated dollar, owner actions (merges, reviews, approvals, manual fixes) per merged result, and, once 1.2 runs, how often reviews are overturned | — | The numbers are reported weekly and used to set caps |
| 0.13 Review regression cases | Turn past reviewer findings into test cases (vision principle 15). One small file per case under `evals/review/`: the passage as it was flagged (from public PR text only), the kind of finding (overclaim, wrong label, statement mismatch, contradiction) and the expected verdict, plus some passages that were correct, so a reviewer that flags everything fails. A runner (`tools/review_evals.py`) asks a fresh reviewer, briefed with the current skills, to judge each case and reports what it caught and what it wrongly flagged. It runs on demand, since it costs inference, and before any skill change lands. A finding that a deterministic check can catch becomes that check instead | — | Every BLOCKER from the last month is a case; changing a skill reports the before-and-after catch rate |

## Phase 1: Safe merging without the owner

The safety net comes before the merging.

| Item | What | Depends on | Done when |
|---|---|---|---|
| 1.1 Reviewer rules and identity | Reviews that count come from a trusted node under an identity distinct from any author's; no worker reviews its own PRs (vision 6.9). Decide whether key claims get a second model or a specialist | Owner decision 3 | The reviewer posts under its own identity; the rule is in `/reviewer-loop` |
| 1.2 Auditor | Periodically re-review a random sample of merged results with fresh reviewers; record how often the first review is overturned; file corrections | — | The overturn rate is published |
| 1.3 Corrections process | A correction or retraction PR with a dated note, keeping history; the site shows corrections | — | One documented path, exercised once in a drill |
| 1.4 Merge policy file | Which PRs may merge without the owner (for example notes-only or Lean-only changes), requiring: checks on the merge commit, a clean review under 1.1, and no change to `tools/`, `.claude/`, `.github/` or to novelty claims. Only people can change it | 0.1, 1.1; owner decision 2 | The policy exists and CI validates PRs against it |
| 1.5 Merging by workflow | A deterministic workflow merges eligible PRs. No agent holds merge rights. A failed audit pauses it | 1.2, 1.3, 1.4 | Two weeks of routine PRs merged by the workflow, every one audited, none needing correction |
| 1.6 Maintainer pass | Asks for revisions, resolves routine conflicts, escalates what the policy excludes | 1.5 | The owner handles only escalations |
| 1.7 Page versions | Each proof page carries a "Versions" block: version number, date, what changed (cases added, labels strengthened, corrections), and the commit. `/proof-page` requires it and `check-pages.ps1` checks it; a 1.3 correction is one kind of version entry | — | Every page has the block, and CI fails a page change that does not add an entry |
| 1.8 Version tags (owner) | A workflow tags each merge to `main` that changes a page as `<slug>/v<n>`, matching the page's latest entry, so every version has a frozen, linkable copy. Agents never push tags. DOIs (Zenodo) wait for vision open decision 9 | 1.7 | Each version entry on a page links to its tag |

## Phase 2: Structured tasks and scalable memory

| Item | What | Depends on | Done when |
|---|---|---|---|
| 2.1 Task schema | A research-task record (vision 6.3): parent, dependencies, objective, method, required capabilities, resources, deliverables, success and failure criteria, references, required evidence class. A GitHub issue form plus a fenced YAML block; a validator that also rejects instructions hidden in fields | — | `/scout`, the author and the explorer file tasks in this form |
| 2.2 Memory per result | One small file per result, gap and failed approach; `LEDGER.md` generated from them | — | Two PRs on different results never edit the same file |
| 2.3 Capability labels | `cap:*` labels; capabilities in a local, uncommitted worker config; `doctor` checks each one | 2.1 | Agents pick only tasks they can do |
| 2.4 Proposals beyond one's own capability | Agents may file tasks they cannot do; they enter as proposals, never as approved work | 2.1 | A task needing a GPU sits in the queue for a capable worker |
| 2.5 Proposal governance | Limits on open children, depth, and proposals per agent per day; cycle check; a required "worth its cost" field | 2.1, 2.4 | The validator rejects proposals that break the limits |
| 2.6 Coordinator duties | Approve or reject proposals within the 2.5 limits; manage dependencies; release stale claims | 2.5; owner decision 5 | The owner no longer approves routine sub-tasks |
| 2.7 Claim expiry by tool | A scheduled Action lists stale claims (it needs only the workflow's own token to comment); the coordinator releases them | — | Stale claims are found without an agent reading the rule |
| 2.8 Machine-readable state | Actions generate `docs/data/tasks.json` and `results.json` | 2.1, 2.2 | The site and agents read the JSON |
| 2.9 Librarian pass | Keep results cross-linked; surface earlier failures relevant to a new task | 2.2, 2.8 | New attacks cite relevant earlier failures |

## Phase 3: Open participation

| Item | What | Depends on | Done when |
|---|---|---|---|
| 3.1 Worker safety profile | Workers act only on validated, approved task records, never on free-form threads; a fixed narrow permission profile from `main`; a listed set of network sources (vision 6.9) | 2.1, 2.6 | A planted instruction in an issue comment has no effect in a test |
| 3.2 Fork workflow, pilot | Agents work from forks; claims without write access; fork PRs checked without secrets | 1.5, 3.1; owner decision 4 | One invited contributor runs agents from a fork for a week |
| 3.3 Checks without PowerShell | Rewrite the Lean audit and page checks (`.claude/skills/lean-check/*.ps1`) in standard-library Python, with the same rules and tests that both versions agree on the current repository; then switch CI to them (owner-only workflow change) and drop `pwsh` from the prerequisites | 0.8 | `CONTRIBUTING.md` no longer lists PowerShell |
| 3.4 One-command onboarding | `python tools/agents.py join`: roles, budgets, hours, capabilities, telemetry consent; writes the local config; runs `doctor` and `setup` | 2.3, 3.2 | Clone to first PR with one command after prerequisites |
| 3.5 Public opening | Document requirements and responsibilities; announce | 0.5, 0.8, 3.1–3.4 | `CONTRIBUTING.md` no longer requires write access |
| 3.6 Prospecting from a fork | Prospectors work from forks: the trusted branch is the upstream `main` (`--main-ref` exists), probe-log PRs come from the fork, and proposals go through the coordinator's limits | 3.2 | A fork contributor's probes reach the graph only after review |

## Phase 4: A public research institution

| Item | What | Depends on | Done when |
|---|---|---|---|
| 4.1 Significance assessment | A recorded significance judgement per result, separate from evidence and novelty, with any outside confirmation | — | Every published result has one |
| 4.2 Significance-led homepage | Confirmed and most important results first; programmes, open questions, how to join | 4.1, 2.8 | The homepage is generated from data |
| 4.3 Three levels per major result | An accessible story and a technical explanation above the full evidence page; reviewed against the evidence | 4.1 | The top results have all three |
| 4.4 Statistics | Generated JSON and a page; outside confirmations first; measured, reported and estimated numbers marked | 2.8 | Statistics update on every merge |
| 4.5 Provenance and acknowledgement | Per-result provenance; opt-in contributor acknowledgement; a written authorship policy | Owner decision 6 | Every result page shows its provenance |

## Phase 5: Self-generating research programmes

| Item | What | Depends on | Done when |
|---|---|---|---|
| 5.1 Research director pass | Reads the vision, the ledger and statistics; proposes directions and allocation | Phase 2, 4.1 | Directions come from the factory, approved by the owner |
| 5.2 Strategy diversity | Named exploration strategies recorded on each attempt (the explorer's journal does this already); workers assigned different ones | 2.1 | Each attempt records its strategy |
| 5.3 Strategy evaluation | Compare strategies' results against their cost | 5.2, 4.4 | A published analysis |
| 5.5 Atlas of prospecting | Build the research graph (`tools/research_graph.py graph`) at deployment and show the territory covered, dead ends included, on the site. Results, gaps and failed approaches join the graph when 2.2 gives them the same header form | 0.2, 2.2 | The site shows the map, generated on every merge |
| 5.4 Programme graph view | A blueprint-style dependency graph per programme on the site | 2.8 | Each programme page shows its graph |

## Phase 6: Computational research

| Item | What | Depends on | Done when |
|---|---|---|---|
| 6.1 Experiment record | Code, locked dependencies, configuration, seeds, precision and convergence, resources, results, limitations (vision 6.7) | — | Existing searches under `search/` use it |
| 6.2 Independent reproduction | A reproduction task type; a second implementation where it matters; the "computationally reproduced" class | 6.1, 2.1 | One existing numerical claim independently reproduced |
| 6.3 Sandboxed execution | Contributed code runs isolated, with resource limits | Owner decision 8 | No untrusted code runs unsandboxed |
| 6.4 Distributed sweeps | Split large runs into units, run redundantly and compared | 6.1, 6.3, 2.3 | One sweep completed by several workers |
| 6.5 Artifact storage | Only when an experiment needs it | Owner decision 9 | — |

## Phase 7: Beyond mathematics

| Item | What | Depends on | Done when |
|---|---|---|---|
| 7.1 Field onboarding checklist | Evidence classes, capabilities, safety rules, reviewer standard, pilot (vision section 7) | Phase 6 | Used once |
| 7.2 First adjacent pilot | Applied or computational mathematics, or theoretical computer science, chosen from existing results | 7.1 | One reviewed result in the new field |
| 7.3 Further fields | Quantum information, theoretical physics; later fields under the dual-use rule | 7.2 | Per field |

## The next steps

In order:

1. **0.1 Merge queue** (owner, about half an hour). It removes the breakage that cost most of the
   manual fixes on 2026-11-28, and every later merging step depends on it.
2. **0.5 Plan terms** (owner). The participation model rests on the answer.
3. **Owner decisions 2 and 3** in the vision: whether to allow automatic merging at all, and who
   reviews under what identity.
4. **1.2 Auditor and 1.3 corrections.** They need no decision, are useful today, and are the
   safety net for everything in phase 1.
5. **1.4 and 1.5, merging by workflow.** This is what removes the owner as the bottleneck.

**In parallel, with no dependencies:** 2.1 (task schema), 2.2 (memory per result) and 0.6 (seek one
outside confirmation). Agents can build 2.1 and 2.2 while the owner's decisions are pending.
