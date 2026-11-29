# Roadmap

Ordered work toward [`VISION.md`](VISION.md). This file changes as work lands; the vision changes
rarely.

**Status:** a proposal for the owner's review (2026-11-28). Nothing below has started unless marked.
Each item becomes a `tooling` issue when the owner approves it, and goes through a PR like
everything else.

## Sequencing principles

- **A credible mathematics factory comes first.** Broad expansion waits until the factory produces
  and maintains results with little owner time.
- **Fix the owner bottleneck before inviting the public.** Opening participation while the owner
  approves and merges everything would only lengthen the queue. So autonomous maintenance (phase 2)
  is built alongside open participation (phase 1), and the public fork workflow opens at the end of
  phase 2, not the start of phase 1.
- **Each item names its dependencies and a "done when".** Items with no dependencies can run in
  parallel.
- **Prefer extending what exists** (section 3 of the vision) over new parts.

## Phase 0: Harden the existing factory (now)

Small changes that remove today's sources of manual fixes. Mostly owner-only, because they touch
CI or repository settings.

| Item | What | Depends on | Done when |
|---|---|---|---|
| 0.1 Merge queue | Enable GitHub's merge queue on `main`, with the `lean` check required; add the `merge_group` trigger to the CI workflow (owner-only file) | — | Two green PRs can no longer break `main` together |
| 0.2 Fresh CI after `main` moves | Covered by 0.1; until then, an agent re-runs a PR's checks when `main` changes | 0.1 | No PR is merged on a stale green |
| 0.3 Popup index without churn | Build `lean-index.json` during deployment instead of committing it, by deploying Pages from an Actions workflow (owner-only file) | — | Lean PRs no longer need to regenerate the index |
| 0.4 Supervisor without console windows | PR #131 | — | Merged; supervisor restarted |
| 0.5 Settle usage pacing | Record per-role spending against the weekly allowance for a week; set default caps from the data | — | Defaults in `tools/agents.py` come from a measured week |

## Phase 1: Structured research tasks (the foundation for everything after)

| Item | What | Depends on | Done when |
|---|---|---|---|
| 1.1 Task schema | A research-task record (vision section 6.3): parent, dependencies, objective, method, required capabilities, resources, deliverables, success and failure criteria, references, required evidence class. Implemented as a GitHub issue form plus a fenced YAML block agents can parse | — | `/scout`, the author and the explorer file new tasks in this form; a validator checks it |
| 1.2 Capability labels | `cap:*` labels; a worker's capabilities in a local, uncommitted config; `doctor` checks each declared capability | 1.1 | The author and formalizer pick only tasks whose capabilities they have |
| 1.3 Proposals beyond one's own capability | The explorer and author may file tasks they cannot do; they enter as proposals (`proposal` label), never as approved work | 1.1 | A GPU or Julia task filed by an agent without either sits in the queue for a capable worker |
| 1.4 Proposal governance | Limits on open children per parent, depth, proposals per agent per day; cycle check on dependencies; a required "worth its cost" field | 1.1, 1.3 | A validator rejects proposals that break the limits |
| 1.5 Claim expiry by tool | A scheduled Action (no secrets needed for reading) that comments on stale claims; a maintainer pass releases them | — | Stale claims are found without an agent reading the rule |
| 1.6 Machine-readable state | Actions generate `docs/data/tasks.json` and `results.json` from issues and the ledger | 1.1 | The site and agents read the JSON, not prose |

## Phase 2: Autonomous maintenance

| Item | What | Depends on | Done when |
|---|---|---|---|
| 2.1 Written merge policy | A machine-checked policy: which PRs may merge without the owner (for example notes-only or Lean-only changes with a clean review and green checks on the merge commit), and which always need people (`tools/`, `.claude/`, `.github/`, novelty claims, new problems). Only people can change it | 0.1 | The policy exists and CI enforces it |
| 2.2 Maintainer role | A trusted maintainer pass that applies 2.1: merges eligible PRs, asks for revisions, resolves routine conflicts, escalates the rest | 2.1 | A week of routine PRs merged without the owner, with no reverts |
| 2.3 Coordinator duties | Approve or reject agent proposals within the 1.4 limits; manage dependencies; release stale claims | 1.4, 1.5 | The owner no longer approves routine sub-tasks |
| 2.4 Auditor | Periodically re-review a random sample of merged results with fresh reviewers; file corrections | — | Audit results are published as statistics |
| 2.5 Corrections process | A correction or retraction PR with a dated note, keeping history; site shows corrections | — | One documented correction path, used at least once in a drill |
| 2.6 Librarian pass | Keep `LEDGER.md` and the notes cross-linked; surface failed approaches relevant to new tasks | 1.6 | New attacks cite relevant earlier failures automatically |
| 2.7 Fork workflow, pilot | Contributors' agents work from forks; claims via a mechanism that works without write access (decision 1 in the vision); CI for fork PRs runs without secrets | 2.1, 2.2, 1.1 | One invited contributor runs agents from a fork for a week |
| 2.8 One-command onboarding | `python tools/agents.py join`: asks for roles, budgets, hours, capabilities, telemetry consent; writes the local config; runs `doctor` and `setup` | 1.2, 2.7 | A new contributor goes from clone to first PR with one command after prerequisites |
| 2.9 Public opening | Announce the fork workflow; document requirements and responsibilities (including each contributor's own plan terms) | 2.1–2.8 | `CONTRIBUTING.md` no longer requires write access |

## Phase 3: A public research institution

| Item | What | Depends on | Done when |
|---|---|---|---|
| 3.1 Significance assessment | A recorded significance judgement per result, separate from evidence and novelty | — | Every published result has one |
| 3.2 Significance-led homepage | Most important results first; programmes, open questions, how to join | 3.1, 1.6 | The homepage is generated from data, not edited by hand |
| 3.3 Three levels per major result | An accessible story and a technical explanation above today's full evidence pages; reviewed against the evidence | 3.1 | The top results have all three |
| 3.4 Statistics | Generated JSON and a page; measured vs reported vs estimated marked | 1.6 | Statistics update on every merge |
| 3.5 Provenance and acknowledgement | Per-result provenance; opt-in contributor acknowledgement; written authorship policy | Decision 4 | Every result page shows its provenance |

## Phase 4: Self-generating research programmes

| Item | What | Depends on | Done when |
|---|---|---|---|
| 4.1 Research director pass | Reads `VISION.md`, the ledger and statistics; proposes directions and allocates attention across programmes | 1.x, 3.1 | Directions come from the factory, approved by the owner |
| 4.2 Strategy diversity | Named exploration strategies recorded on each attempt; workers assigned different strategies | 1.1 | Each attempt records its strategy |
| 4.3 Strategy evaluation | Compare strategies' results against their cost | 4.2, 3.4 | A published analysis |
| 4.4 Programme graph view | A blueprint-style dependency graph per programme on the site | 1.6 | Each programme page shows its graph |

## Phase 5: Computational research

| Item | What | Depends on | Done when |
|---|---|---|---|
| 5.1 Experiment record | Code, locked dependencies, configuration, seeds, precision and convergence, resources, results, limitations (vision 6.7) | — | Existing searches under `search/` use it |
| 5.2 Independent reproduction | A reproduction task type; a second implementation where it matters; "computationally reproduced" evidence class | 5.1, 1.1 | One existing numerical claim independently reproduced |
| 5.3 Sandboxed execution | Contributed code runs isolated with resource limits | Decision 6 | No untrusted code runs unsandboxed |
| 5.4 Distributed sweeps | Split large runs into units with redundant execution and comparison | 5.1, 5.3, 1.2 | One sweep completed by several workers |
| 5.5 Artifact storage | Only when an experiment needs it | Decision 7 | — |

## Phase 6: Beyond mathematics

| Item | What | Depends on | Done when |
|---|---|---|---|
| 6.1 Field onboarding checklist | Evidence classes, capabilities, safety rules, reviewer standard, pilot (vision section 7) | 5.x | The checklist is in the vision and used once |
| 6.2 First adjacent pilot | Applied or computational mathematics, or theoretical computer science, chosen from existing results | 6.1 | One reviewed result in the new field |
| 6.3 Further fields | Quantum information, theoretical physics; later fields under the dual-use rule | 6.2 | Per field |

## The highest-leverage next step

**Phase 1.1: the structured research-task schema.**

Why this one:
- **Almost everything later depends on it:** capability scheduling, proposals beyond one's own
  capability, proposal governance, the task graph, statistics, the fork workflow's claims, and the
  director's allocation.
- **It needs no new infrastructure** and no change to permissions: an issue form, a small
  validator, and updates to `/scout`, `/author-loop` and `/explorer-loop`.
- **It pays off immediately** in the current factory: sub-issues and follow-ups would carry their
  context in a form the next agent can use without re-reading a long thread.

**Alongside it, for the owner (about half an hour, owner-only files):** Phase 0.1, the merge queue.
It removes the class of breakage that cost most of today's manual fixes, and it is the
prerequisite for any automatic merging in phase 2.
