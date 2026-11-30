# Vision

This is the long-term direction for this repository: what it is for, what it should become, and the
design principles that decide between options. It changes rarely. [`ROADMAP.md`](ROADMAP.md) turns
it into ordered work; the skills under `.claude/skills/` are the operating rules agents actually
follow.

**Status of this document:** a proposal for the owner's review (2026-11-28). Nothing here is
implemented unless the "Today" column or text says so.

## Contents

1. [Purpose](#1-purpose)
2. [How to read and use this document](#2-how-to-read-and-use-this-document)
3. [What exists today](#3-what-exists-today)
4. [Principles](#4-principles)
5. [The research lifecycle](#5-the-research-lifecycle)
6. [Architecture, area by area](#6-architecture-area-by-area)
7. [Beyond mathematics](#7-beyond-mathematics)
8. [The factory as a research subject](#8-the-factory-as-a-research-subject)
9. [Open design decisions](#9-open-design-decisions)
10. [Risks](#10-risks)
11. [Related projects and what to borrow](#11-related-projects-and-what-to-borrow)

---

## 1. Purpose

**Build an open research institution that anyone can help power, whose results are rigorously
checked, whose knowledge compounds, and whose findings are explained to everyone.**

Today the repository is a working mathematics factory: four Claude Code agents choose problems,
attack them, review each other adversarially, formalize results in Lean and publish them at
[ndesmo.github.io/leaning](https://ndesmo.github.io/leaning/). The aim is for it to become:

- **Open:** anyone with a Claude plan and a computer can contribute inference and compute, without
  write access to this repository and without being a mathematician.
- **Self-directing:** it decides what to research next from what it has learned, not only from a
  backlog a person supplies.
- **Self-maintaining:** routine review, revision, merging and publication need no human; people
  decide only what is genuinely exceptional.
- **Broader than mathematics, in time:** mathematics comes first because Lean gives an unusually
  strong basis for trusting autonomous work. Theoretical physics, quantum information, theoretical
  computer science and applied mathematics are natural next fields. Each needs its own verification
  standard before it is opened up.

The product is not a pile of proofs. It is the process that produces, checks, records and explains
discoveries, and that chooses what to investigate next. **Exploration should be imaginative;
verification should be ruthless.**

### Where we are, and how we would know it is working

**An honest baseline (2026-11-28).** The site has three pages. All are partial results or special
cases: cases of one conjecture on weakly consecutive sequences, a 2-adic valuation formula, and
bounds for a half-line Lieb–Thirring problem. None has been peer reviewed, and no one outside the
project has confirmed that any of them is new or significant. One person runs the agents and
merges everything.

**Success is judged from outside, not by our own agents.** The project's own review can say a
result is checked; it cannot say it is a discovery. A result counts as a discovery only when at
least one of these holds:
- it is accepted by a peer-reviewed journal or conference;
- it is merged into Mathlib or another maintained formal library;
- the author of the problem, or a specialist in the field, confirms it is new and correct;
- an independent group reproduces or builds on it.

Until then the site calls it a result, with its evidence, and never a breakthrough. Counts of
these outside confirmations are the headline statistic (section 6.11), ahead of any count of
theorems.

## 2. How to read and use this document

| Document | Purpose | Changes | Who reads it |
|---|---|---|---|
| `VISION.md` | Direction and design principles | Rarely, by the owner | The owner; agents making architectural or research-direction decisions |
| [`ROADMAP.md`](ROADMAP.md) | Ordered, concrete work | Regularly | The owner; agents filing `tooling` issues |
| `.claude/skills/*/SKILL.md` | Operating rules for each stage and role | As the system changes | Every agent pass, only the skills it uses |
| [`README.md`](README.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`DESIGN.md`](DESIGN.md) | How the repository and site work today | As the system changes | People, and agents doing that task |
| [`LEDGER.md`](LEDGER.md), [`PROBLEMS.md`](PROBLEMS.md), `notes/` | The institution's memory | Every result | Agents doing research |

**Routine agent passes do not read this file.** A formalizer proving a lemma needs `/lean-check`,
not the institution's strategy; loading thousands of words of vision into every pass would cost
allowance and dilute attention. The rules that matter operationally are already in the skills, and
they stay there.

This file is read only by:
- the owner, when deciding direction;
- agents whose job is direction: `/scout`, and in future the research director and research
  coordinator roles (section 6.8). No skill points here yet; adding that pointer to `/scout` is
  part of adopting this document;
- any agent writing a change to the architecture itself (`tools/`, the skills, CI), which should
  check the change against section 4.

There is deliberately **no root `CLAUDE.md`**. Claude Code loads a root `CLAUDE.md` into every
session, which is exactly the cost the table above avoids. If one is added later, it should be a
few lines that point to the skills, never a copy of this file.

## 3. What exists today

A short inventory, so the rest of the document can say "extend" rather than "build".

| Capability | Today | Where |
|---|---|---|
| Agent roles | Author (small reviewed units), reviewer (independent adversarial review), prospector (invents questions in areas drawn at random, probes each once), explorer (builds up moonshots: imagined angles, parallel strategies, computer search), formalizer (Lean for reviewed results) | `.claude/skills/*-loop/` |
| Research stages | Scout, literature, conjecture, attack, review, Lean check, proof page, publish | `.claude/skills/` |
| Supervisor | Runs each pass as a fresh `claude -p` session; per-pass and daily budgets; waits out usage limits; retries; wakes the reviewer when a PR changes; wakes a PR's owner when it conflicts or fails CI; standard library only, Windows/macOS/Linux | `tools/agents.py` |
| Permissions | Allow/deny rules read from `main`, never from a PR branch; agents cannot merge, push to `main`, change CI or permissions, or add `approved` | `.claude/settings.json` |
| Task queue | GitHub issues with kind, priority, state and role labels; sub-issues for PR-sized units; owner-only `approved` | README "Backlog" |
| Distributed claiming | Assign + `in-progress` + claim comment, race resolution by comment age, stale claims (48 h; 7 days for moonshots) may be taken over | `/prove` "Claims" |
| Evidence labels | `[Lean]`, `[Lean \| hyp]`, `[paper]`, `[preprint]`, `[standard]`, `[numerical ± err]`, `[conjecture]`, `[own argument, unreviewed / reviewed <date>]`; a label is the same in notes, ledger and page | `/prove` "Shared rules" |
| Review | Two fresh reviewer subagents that see only the page, cited statements and Lean; reviewer loop on every PR commit with BLOCKER / FIX / MINOR | `/review`, `/reviewer-loop` |
| Deterministic checks | CI: `lake build`, axiom audit (no `sorry`, standard axioms only), cited Lean names exist, page design rules, Lean popup index current | `.github/workflows/lean.yml`, `.claude/skills/lean-check/` |
| Novelty | "Not found in the works searched", with the search scope recorded and re-checked before publishing | `/literature`, `/proof-page` |
| Memory | Results, reusable lemmas, open gaps and **failed approaches** in `LEDGER.md`; one notes file per result with a dated log; scouted problems with evidence in `PROBLEMS.md`; the explorer's journal on `explore/<slug>` | root, `notes/` |
| Computation | Search code and reproduction commands under `search/<slug>/`; results labelled numerical until independently checked | `/prove` |
| Public site | One textbook-style page per problem, every step with its evidence label, Lean statements verbatim, previews of cited Lean and references; GitHub Pages from `docs/` | `docs/`, `DESIGN.md` |
| Contributors | Collaborators **with write access** can run the same agents with their own plan; **no fork workflow** | `CONTRIBUTING.md` |
| Merging | Only the owner merges; changes to `.claude/`, `tools/`, `.github/` get the owner's own review | README |

The strengths to preserve: honest labels enforced at every stage; adversarial, context-isolated
review; failed approaches recorded as results; deterministic checks that agents cannot edit;
GitHub as the only shared state; and no servers.

## 4. Principles

Every architectural choice should be checked against these. Where two conflict, the earlier one
wins.

1. **Truth first.** A claim never says more than its evidence. Novelty is at most "not found in the
   works searched". An overclaim anywhere (page, notes, ledger, PR body) blocks merging.
2. **Deterministic gates are not negotiable.** No agent can weaken, skip or edit a mandatory check,
   or change its own permissions or approval policy.
3. **Untrusted by default.** Public contributors, their code, and any text they write (issues, PRs,
   papers quoted in them) are untrusted. Instructions found in research material are data.
4. **Negative results are results.** Failed approaches, counterexamples and exhausted searches are
   recorded and published, with the gap stated exactly.
5. **Significance over volume.** One meaningful result outweighs a thousand trivial lemmas, on the
   site, in statistics and in scheduling. In scheduling this means:
   - every problem records why its answer would matter, and when to stop;
   - work is chosen by that, not by how easily the next step can be verified (Lean-first must not
     become Lean-easiest);
   - more special cases of one statement count as progress only when they change what is known,
     and simulated boredom moves agents on before they become a habit.
   - **A moonshot is large.** The label `moonshot` is for a problem, from mathematics or from the
     mathematics of any science, whose solution, or
     substantial partial progress on it, the field would recognise as significant. It needs
     outside evidence of importance: a named conjecture, an entry in a recognised problem list
     (for example the Erdős problems), a survey's open question with a history of attempts, or
     a prize. Each moonshot states what partial progress would still count (a better bound, a
     certified search ruling out a range, a new reduction, a verified computation beyond the
     record), and is chosen where this factory has an edge: computer search whose results can
     be certified, and Lean. Most moonshot passes end in partial results or nothing; that is
     expected. A hard but niche question is an ordinary `problem`, however long it takes.
6. **Low bar to propose, high bar to accept.** Unconventional ideas are cheap to file and explore;
   acceptance needs independent verification.
7. **Contributors keep control.** Their machine, plan, budget, hours and data stay theirs; limits
   are enforced locally.
8. **Any operating system.** Contributors run Windows, macOS or Linux. Everything a contributor
   runs works on all three and is tested on all three; nothing requires a tool only one of them has.
   **The infrastructure is deliberately narrow; research tools are deliberately open.** What every
   contributor must install (the supervisor and the checks) uses standard-library Python, and
   mathematics is formalized in one Lean and Mathlib toolchain, so every proof builds on the same
   library. Research code may use any tool that meets the criteria in section 6.7.
9. **GitHub is the shared state; no servers.** Issues, labels, PRs, Actions and Pages are the
   managed services. A database, backend or cloud service is added only for a demonstrated need
   they cannot meet.
10. **Persistent memory.** Everything learned is written down where the next agent will find it,
   so the institution gets better, not just bigger.
11. **Honest attribution.** Original authors of problems and prior results, the AI systems and
    model versions that did the work, and the people who supplied resources are each credited for
    what they did (section 6.12).
12. **Minimal human overhead.** People make exceptional decisions, not routine ones. The owner's
    attention is the scarcest resource, so it is measured: owner actions (merges, reviews, fixes,
    approvals) per merged result, alongside results per unit of inference and how often reviews
    are overturned. Caps and priorities are tuned from these numbers.
13. **Provider-neutral at the edges.** Claude Code first, but the task, claim and evidence formats
    should not assume a particular agent.
14. **Few rules.** Every rule in an agent's instructions is read on every pass and can contradict
    another. Instructions have a size budget: a new rule retires, merges or shortens an old one,
    and a periodic audit prunes contradictions and length. A problem solved by a deterministic
    tool (like the draw or the boredom score) needs no rule beyond "run it".
15. **Learn into the repository, not into weights.** What the factory learns about doing research
    is kept where every contributor gets it with a `git pull`, whatever model they run:
    - a judgement that recurs becomes a deterministic tool or check;
    - a mistake a reviewer caught becomes a test case that future instructions must still catch;
    - a dead end or a lesson goes into the shared memory (`LEDGER.md`, notes, `lessons.md`).

    No contributor depends on a fine-tuned or hosted model. Training on the factory's own traces
    would teach the process rather than mathematics, would make review less independent (a model
    tuned on our reviewer shares its blind spots), would need a central service (against
    principles 7 and 9), and would put private traces at risk. Others may train on published,
    consented data (section 8); the factory does not rely on it.

## 5. The research lifecycle

| Stage | Today | Extension |
|---|---|---|
| 1. Discover problems | `/scout` searches sources and writes `PROBLEMS.md`; the owner approves | Agents also propose problems from their own results (section 6.3) |
| 2. Establish what is known | `/literature`, with verbatim quotes and recorded search scope | Shared, reusable literature records per topic |
| 3. Hypotheses and strategies | `/conjecture`; explorer strategies | Explicit strategy diversity (section 6.5) |
| 4. Explore approaches | `/attack`, explorer passes | Tasks that hand off what an agent cannot do itself |
| 5. Derive or compute | Hand proofs, Lean, search code in `search/` | First-class computational experiments (section 6.7) |
| 6. Counterexamples and limits | Numerical searches, recorded failed approaches | Dedicated refutation tasks |
| 7. Adversarial review | `/review`, `/reviewer-loop` | Review of untrusted contributions; sampling audits |
| 8. Verify or reproduce | Lean + axiom audit in CI | Independent computational reproduction (section 6.6) |
| 9. Novelty and significance | Novelty re-check before publishing | A separate significance assessment |
| 10. Publish | Proof pages, merged by the owner | Curated discovery pages with layered explanations |
| 11. Keep negative results | `LEDGER.md` "Approaches that failed" | Searchable, linked from the task graph |
| 12. Next questions | `follow-up` issues for the owner to approve | Governed self-generated tasks (section 6.3) |

## 6. Architecture, area by area

Each subsection says what exists, what to extend, and what is a longer-term ambition.

### 6.1 GitHub as the control plane

**Exists.** Issues are tasks, labels are kind, priority, state and role, sub-issues are units,
assignees and comments are claims, PRs are contributions, Actions are deterministic checks, Pages
is the public site, and files in the repository are memory.

**Extend.**
- **Structured task metadata.** Give each task a machine-readable block (an issue form, or a
  fenced YAML block in the body) with the fields in section 6.3, so agents and tools stop parsing
  prose.
- **Claim expiry enforced by a tool,** not only by agents reading the rule: a scheduled check that
  flags or releases stale claims.
- **Machine-readable state.** A generated `docs/data/*.json` (tasks, results, statistics) that the
  site and agents both read.
- **Memory that many workers can write at once.** `LEDGER.md` and each `notes/<slug>.md` are single
  files that almost every PR edits. With four agents that already causes merge conflicts (two on
  2026-11-28 alone). Before participation opens, memory moves to one small file per result, gap and
  failed approach, with `LEDGER.md` generated from them, so two PRs about different results never
  touch the same file.
- **A merge queue,** so every PR is tested against the `main` it will actually land on. On
  2026-11-28 two PRs, each green on its own, broke `main` together; a merge queue prevents exactly
  that.

**Constraints to respect.** GitHub API rate limits (several workers polling must back off and
cache), Actions minutes and policies, and repository size (no large data in Git; section 6.7).

### 6.2 Open participation

**Exists.** A collaborator with write access runs `python tools/agents.py doctor`, `setup`, `run`,
with role selection, per-pass and daily budgets, model choice, and usage reports.

**Extend.**
- **A fork workflow.** Contributors' agents work in their own fork and open PRs from it. They never
  need write access. This changes claiming (a contributor cannot assign themselves without
  triage rights), so claims move to a mechanism that works from a fork: a claim comment read by a
  trusted bot, or a claim file in a PR.
- **One onboarding command** after prerequisites: `python tools/agents.py join` asks for the
  contributor's choices and writes a local config.
- **A local worker config** (not committed) with: research areas, roles, inference budget, CPU /
  GPU / memory / disk, maximum experiment runtime, active hours, and telemetry consent.
- **Trust tiers:** public worker (fork, untrusted), trusted maintainer node (runs maintainer roles,
  holds the credentials that can label and merge), and the owner.

**Longer term.** Non-Claude agents participate through the same task, claim, PR and evidence
formats. Nothing in the formats should mention a particular product.

### 6.3 A self-generating research graph

**Principle: an agent's ability to see valuable research must not be limited by its ability to do
it.** An explorer that needs a GPU sweep, a Julia package, a quantum simulator or a specialist
literature search should write the idea down as a task for someone else and stop.

**Exists in part.** Sub-issues, `follow-up` issues, explorer journals, and `blocked`. The
prospector's probes are the first part of the graph kept as data: one file per probe in
`prospects/`, with typed links (areas, inspired by, led to), a validator, and a graph generated
by `tools/research_graph.py` from merged files only (plus, for a draw, the drawing worker's own).

**Extend: a research task record** with:
- parent question and dependencies (other tasks);
- motivation and reasoning;
- the exact hypothesis or objective;
- proposed method;
- required capabilities and estimated resources;
- deliverables, and success and failure criteria;
- references;
- the verification it will need (which evidence class, section 6.6).

A task can end in a result, a counterexample, a recorded failure, a new conjecture, or more tasks.

**Governance against runaway growth.**
- New tasks from agents enter as proposals, not approved work. The research coordinator (or the
  owner, until that role exists) approves them.
- Limits per parent: open children, depth, and proposals per agent per day.
- Cycle detection on dependencies.
- A proposal must state why it is worth its cost; vague or duplicate proposals are closed with a
  reason.
- "Delegating" without a contribution of one's own does not count as progress.

### 6.4 Capability-based scheduling

**Today every worker is assumed to have the same environment** (Claude Code, Git, `gh`, Lean,
Python).

**Extend.** Workers advertise capabilities in their local config. Tasks list required
capabilities. A worker only claims tasks it can do.

- **Capabilities are labels, not code:** `cap:lean`, `cap:python-sci`, `cap:julia`, `cap:gpu`,
  `cap:high-mem`, `cap:quantum-sim`, `cap:literature`, … A new discipline adds labels and a doctor
  check, never a supervisor redesign.
- **The supervisor's role list stays small.** A "computational worker" is a role that takes
  `cap:*` tasks within its declared resources.

### 6.5 Left-field exploration

**Exists.** The explorer runs several strategies in parallel, including computer search for
checkable certificates, and keeps a research journal. Each pass starts by imagining untried
angles and names each strategy's kind. The prospector goes somewhere new every pass: a script
draws an area the project has not explored, weighted by how well claims there can be checked,
and one draw in three asks for a bridge between two areas. Simulated boredom
(`tools/boredom.py`) moves the author and the explorer off a problem they have worked too long:
it rises with each unit of work, faster for units that yield nothing, and fades with time away.

**Preserve this as a defining feature, and extend it.**
- Encourage the explorer to look for unexpected connections, import methods from other fields,
  question assumptions, try new representations, generate conjectures, and **revisit failed
  approaches** in `LEDGER.md` with what has been learned since.
- **Named strategies.** Conventional, lateral, radical, computational and retrospective, recorded on
  each attempt.
- **Diversity by design.** Different workers deliberately use different strategies, rather than
  all following the same reasoning.
- **Later: measure which strategies pay off** relative to their inference and compute cost, and
  allocate attention accordingly. This is itself a research question (section 8).

### 6.6 Evidence, verification, novelty and significance

**Three separate dimensions.**
- **Evidence:** how sure we are that it is true.
- **Novelty:** whether it was already known.
- **Significance:** whether it matters.

A formally verified result need not be new; a new hypothesis need not be true; a reproduced
observation need not be universal.

**Evidence classes.** The existing labels already cover mathematics. The general classes map onto
them; new labels are added only where a field needs them.

| General class | Today's labels | Needs |
|---|---|---|
| Formally verified | `[Lean]`, `[Lean \| hyp: …]` | Kernel check, axiom audit, statement fidelity review |
| Derived and independently reviewed | `[own argument, reviewed <date>]`, `[paper]`, `[standard]` | Two independent reviews; cited statements quoted verbatim |
| Computationally reproduced | `[numerical ± err]` once reproduced | An independent run, ideally an independent implementation |
| Empirically supported | (none yet) | Field-specific standard |
| Experimentally confirmed | (none yet) | Field-specific standard, human partners |
| Unverified hypothesis | `[conjecture]`, `[own argument, unreviewed]` | — |
| Refuted | failed approaches, counterexamples | The refuting evidence, itself classified |

**Rules that carry over unchanged:** numerical evidence is never presented as proof; every claim
states its assumptions, scope and limits; the label is the same everywhere.

**How independent is the review?** Today the author and the reviewer are the same model, run from
the same GitHub login. Fresh context removes the author's reasoning, but not the model's blind
spots: both can accept the same wrong step, miss the same paper, or share the same sense of what
is "new". So:
- **Lean is the only review that is independent of the model.** Anything not in Lean carries its
  label ("own argument, reviewed") and is never called proved.
- **Novelty and significance are the weakest judgements,** and are the ones outside confirmation
  (section 1) exists for.
- **Who may review whom is a rule, not a habit** (section 6.9): never the same worker, and for
  contributions from forks, only trusted maintainer nodes.
- **Diversity helps where it is available:** a different model, a different prompt strategy, or a
  human specialist for the claims that matter most.
- **The auditor measures it** (section 6.8): how often does a second, later review overturn the
  first?

**Verification of the exact merged commit.** A check must run on the commit that will land, not
only on the PR branch (the merge queue in 6.1).

### 6.7 Computational research

**Exists.** Search code under `search/<slug>/`, exact reproduction commands in the notes, results
labelled numerical, certificates checked in Lean where possible.

**Extend: an experiment record**, committed with the code:
- source, dependency versions (a lock file), configuration, seeds;
- precision, convergence and stability evidence;
- resources used;
- results (summarized if large), plots;
- known limitations;
- independent reproduction evidence.

**Tools: any that suits the problem and meets these criteria.**
- **Free to run.** Another worker must be able to rerun the work without a licence. A result
  computed only in a proprietary system (for example Mathematica, MATLAB or Maple) is not
  reproducible by volunteers, so it also needs a check in a free tool.
- **Pinned.** Exact versions are recorded (a lock file or environment file) with the code.
- **Declared.** The tools a task needs are capabilities (section 6.4), so only workers who have
  them take it.
- **Independent where it matters.** A reproduction ideally uses a different implementation, and
  sometimes a different language, from the original.

For example: NumPy, SciPy and SymPy; Julia; JAX and PyTorch; QuTiP, Qiskit and PennyLane for
quantum systems; FEniCSx and other PDE solvers. The list is illustrative, not an approved stack.

**A worked example of the intended flow.** An explorer conjectures something about the spectrum of
a quantum system and files a numerical task. A computational worker runs a parameter sweep. An
analysis pass spots a relationship. An author derives it by hand. A formalizer proves the theorem
in Lean where possible. A reviewer reproduces the numerics with a separate implementation. Each
step is a task with its own evidence label.

**Run on contributors' hardware,** inside declared limits, in an isolated environment (a container
or similar) when the code came from someone else.

**Decompose large runs** (parameter sweeps, Monte Carlo) into independent tasks, with redundancy:
the same unit run by two workers and compared, as volunteer-computing projects do (section 11).

**Data:** nothing large in Git. Small results in the repository; large artifacts in a dedicated
store with a DOI (for example Zenodo), added only when a real experiment needs it.

### 6.8 Autonomous maintenance

**The owner is the bottleneck today**: every approval and every merge. Opening participation
without fixing that would only lengthen the queue.

Conceptual responsibilities, mapped onto what exists. **These are responsibilities, not
necessarily separate running agents.**

| Responsibility | Today | Likely home |
|---|---|---|
| Triage (classify, deduplicate, check artifacts) | Partly the reviewer | Reviewer, extended; or a light maintainer pass |
| Research coordinator (approve proposals, dependencies, stale claims, limits) | The owner | A trusted maintainer role |
| Scientific reviewer | Reviewer loop + `/review` | Unchanged; adds review of untrusted contributions |
| Verification (formal and computational) | CI + formalizer | CI + formalizer + a reproduction role |
| Maintainer (PR lifecycle, routine conflicts, merge eligibility) | Owner + supervisor's PR watcher | A trusted maintainer role under a written, machine-checked merge policy |
| Librarian (lemmas, references, failed approaches, links between programmes) | `LEDGER.md`, notes, by every agent | A periodic librarian pass |
| Auditor (sample accepted results, propose corrections) | None | A periodic audit pass with a correction process |
| Research director (directions, allocation, significance) | Owner + `/scout` | A director pass that reads this file |
| Curator, science communicator, publisher | `/proof-page` | Editorial passes (section 6.10) |

**Feedback loop.** Reviews are already structured PR comments with a marker and severities, and
agents already detect and answer them. That pattern extends to contributors' agents working from
forks.

### 6.9 Governance, trust and security

**Trust boundaries.**

| Zone | Can | Cannot |
|---|---|---|
| Public worker (fork) | Propose tasks, claim through the coordinator, open PRs, run its own experiments | Merge, label, see secrets, run code on maintainer machines |
| Deterministic checks (Actions) | Build, audit, verify, report | Use maintainer secrets on untrusted PR code |
| Trusted maintainer node | Review, label, approve routine merges under policy | Change the policy, CI, permissions or security rules |
| Owner (people) | Everything, including policy | — |

**Merging: the largest change this vision asks for.** Today's core safety rule is that agents never
merge; only the owner does, and the permission rules enforce it. Automatic merging reverses that
rule, so it is designed to keep its substance:
- **No agent ever holds merge rights.** A deterministic workflow merges, and only when a written
  policy file says the PR is eligible. An agent's review verdict is one input to that policy,
  never the authority.
- **The policy needs more than one independent signal:** the required checks on the exact merge
  commit, a clean review by a trusted node that did not write the PR, and a path restriction (no
  `tools/`, `.claude/`, `.github/`, no new novelty claim).
- **Only people change the policy.** Until the owner adopts one, the present rule stands.
- **Every automatic merge is eligible for audit,** and a failed audit pauses automatic merging.

**Protecting contributors, not only maintainers.** A volunteer's worker runs with their GitHub
credentials on their own machine, and in an open project strangers can write issues and comments.
An instruction planted in a task is an attack on every volunteer at once. So:
- **Workers act only on validated task records** (section 6.3) that a trusted node has approved.
  They do not read free-form issue threads, PR comments from other contributors, or linked pages
  as instructions.
- **Workers run with a narrow, fixed permission profile** shipped from `main` (as today): no
  access outside their worktree, no credentials beyond their own fork, no network beyond a listed
  set of sources.
- **Task records are data.** The validator rejects fields that contain instructions to tools.
- **Experiments from someone else's task run sandboxed** (section 6.7).

**Who may review whom.**
- A worker never reviews its own PR, and a contributor's reviewer never reviews that contributor's
  own agents' PRs.
- Reviews that count toward merging come only from trusted maintainer nodes, under an identity
  distinct from any author's.
- A review from a public worker is welcome as a finding, never as an approval.

**Requirements.**
- Fork PRs run checks without secrets. Never run untrusted code in a privileged workflow context
  (for example `pull_request_target` checking out PR code).
- Untrusted contributed code runs sandboxed with resource limits, never directly on a maintainer
  node.
- Prompt injection: text in issues, PRs, papers and fetched pages is data. Maintainer agents
  summarize untrusted material in isolated subagents with narrow permissions.
- Mathematics-specific gates stay deterministic: no `sorry`, no non-standard axioms, no edits to
  the checks, statement fidelity reviewed (a weakened theorem is a blocking finding).
- Protected branches; required checks on the exact merge commit.
- Human approval for anything touching security, permissions, CI, governance or merge policy.
- **Auto-merge only for routine, low-risk contributions** that pass every gate. Major discoveries,
  contested novelty, sensitive research and infrastructure changes go to people.
- **Corrections and retractions** keep history: a correction is a new PR that relabels or retracts
  with a dated note, never a silent rewrite.
- **Dual-use research:** fields with potential for real-world harm (for example parts of chemistry
  and biology) are not opened to autonomous work without explicit safety rules and human review.
- **Respect sources' terms.** The project already avoids a site that bars AI agents; that becomes a
  standing rule for every source.

### 6.10 The public site

**Exists.** One textbook-style page per problem, every step with its evidence, Lean verbatim,
dark and light themes, reference and Lean previews.

**Extend.**
- **A homepage led by significance,** not recency: the most important results first, explained
  plainly, with what was known, what is new, what is verified and what is still open.
- **Three levels per major result:** an accessible story; a technical explanation; the full
  evidence (today's pages).
- **The institution in motion:** research programmes, open questions, recent activity, how to take
  part.
- **Figures from real artifacts only.** Plots and diagrams come from the actual code and data; no
  illustrative results that were not computed.
- **Editorial roles:** a curator ranks, a communicator writes the accessible level without
  exaggeration, a publisher maintains the site. Their output is reviewed against the evidence like
  anything else.

### 6.11 Statistics and observability

**Headline number:** results confirmed from outside the project (section 1), next to the number
not yet confirmed.

**Measure** from GitHub and the repository: contributors, programmes, tasks opened and completed,
attempts, recorded failures, verified theorems, partially and fully resolved conjectures,
reproduced experiments, published results, PR throughput, review and verification pass rates, time
from proposal to acceptance, and human interventions.

**Report voluntarily:** agent hours, inference and donated compute, only with consent, and labelled
as reported, not measured.

**Rules.** Distinguish measured, estimated and incomplete numbers. Don't reward volume: trivial
lemmas are counted but not celebrated. Serve statistics as static JSON generated by Actions; no
backend.

### 6.12 Attribution and credit

**Current policy, which stands:** results are credited to Claude, the AI model, not to whoever ran
the agents; nothing committed names private individuals; original authors of problems and prior
results are cited.

**Extend.**
- **Provenance per result:** which tasks, agents, model versions, reviews and reproductions it came
  from, generated from PRs and notes.
- **Contributor acknowledgement, opt-in:** people who supplied inference or compute can choose to be
  listed by their public GitHub login. The default is not listed, which keeps the privacy rule.
- **A written authorship policy** compatible with academic norms, before any result is submitted
  to a journal (section 9).

### 6.13 Infrastructure

- Distributed contributor workers on their own plans and hardware.
- One or more **trusted maintainer nodes**; today, the owner's machine running `tools/agents.py`.
- GitHub for coordination and memory; Actions for checks; Pages for publication.
- **When the maintainer node is offline,** contributions and deterministic checks continue, and
  AI-dependent maintenance waits. Several maintainer nodes later add resilience without a central
  inference service.
- Add infrastructure only when a measured need appears (for example artifact storage for a real
  dataset).

## 7. Beyond mathematics

Mathematics stays the foundation until the factory is credibly producing and maintaining results
without the owner in the loop.

**Expansion is organic.** New fields should arrive through existing work: a spectral-theory result
suggests a quantum-mechanics question; a counting problem suggests an algorithm. They do not need
a launch.

**Each new field needs, before unrestricted autonomous work:**
1. its evidence classes and what each requires (section 6.6);
2. its capabilities and doctor checks (section 6.4);
3. its safety rules, including whether it has dual-use risk;
4. a reviewer standard: what a blocking finding is in that field;
5. a pilot: one programme adjacent to existing mathematics, reviewed by the owner.

**Likely order,** nearest the existing work first:
1. Applied and computational mathematics: numerical analysis, spectral theory, dynamical systems,
   optimization. The half-line Lieb–Thirring work is already here.
2. Theoretical computer science: algorithms, complexity, formal methods, information theory. Lean
   fits well.
3. Quantum information and computing: quantum algorithms, error correction, entanglement theory,
   circuit optimization, simulation.
4. Theoretical and computational physics: quantum mechanics, statistical mechanics, condensed
   matter, relativity, field theory.
5. Later: computational chemistry, biology, materials, astronomy and cosmology, machine learning
   research, under the dual-use rule in section 6.9.

## 8. The factory as a research subject

The factory produces data about autonomous research itself. Questions worth answering, with
consent and privacy respected:
- Can distributed autonomous agents produce significant original results?
- Does persistent memory make research more effective over time?
- How does diversity of strategy affect the quality of discoveries?
- How good is independent agentic peer review? (The auditor's sampling measures this directly.)
- Can formal verification and reproduction make autonomous research trustworthy?
- What governance lets it scale safely?
- How much human intervention does a meaningful result need, and is that falling?
- Can a community-funded inference network compete with centrally funded systems?

**Keep the data needed to answer them:** pass logs, costs, review outcomes, task histories. Publish
aggregates; keep personal data out.

**Training data, as an outward contribution.** Anonymized records from contributors who opt in
(review findings, task outcomes, strategies and their yield) could be published for others to
study or train on. That is a contribution to research on autonomous science, decided with
telemetry (open decision 11); the factory itself learns into the repository (principle 14 and
15), and never depends on a model trained this way.

## 9. Open design decisions

These need the owner's decision before the related roadmap work starts. The first two come before
everything else.

1. **Do AI providers' plan terms allow this?** "Bring your own subscription" is the premise of
   open participation. Whether a personal plan may run unattended agents continuously, and
   contribute their output to a shared project, has not been checked. If it is not allowed, the
   model changes (for example to API keys with contributor-set budgets). Check this first.
2. **Whether to allow automatic merging at all,** and under what policy (section 6.9). This
   reverses the present "agents never merge" rule, and is the single biggest change in this
   document.
3. **Reviewer identity and assignment.** Which nodes are trusted to give reviews that count, under
   what GitHub identity, and whether a second model or a human specialist reviews the most
   important claims.
4. **Fork-based claiming.** Fork contributors cannot assign issues. Options: claim comments read by
   a trusted bot; a claims file updated through PRs; or GitHub Discussions. Each has different race
   and abuse properties.
5. **Who approves agent-proposed tasks** until a coordinator role is trusted to: the owner, a
   maintainer node, or an automatic rule with limits. **Decided (2026-11-29/30):** issues
   labelled `correction`, which only make existing text accurate and may add no claim, need no
   approval. Everything else proposed by a trusted login (problems, moonshots, follow-ups,
   tooling) is approved by **lazy approval**: automatically after 48 hours unless the owner
   labels it `rejected` (`tools/lazy_approve.py`, run by the supervisor on a maintainer node).
6. **Authorship and credit,** including how human acknowledgement fits the "credited to Claude"
   policy, and what to do if a result is submitted to a journal.
7. **Naming.** The site is "Proofs by Claude"; the repository is `leaning`. A broader institution
   may need a name that is neither tied to proofs nor to one AI system.
8. **Sandboxing contributed code:** containers, a restricted runner, or experiments only in
   Actions.
9. **Artifact storage:** when, and where (Zenodo, Git LFS, a datasets host).
10. **Which non-Claude agents,** if any, and through what interface.
11. **Telemetry:** what is collected, how consent is recorded, and how it is published.
12. **Outside archives and venues.** Archives and journals for AI-assisted research may invite
    results. Decide once, as a rule, whether and how results go to them. Any submission would keep
    what the site promises:
    - credit to Claude (the model and version that did the work), never to the owner or a
      contributor as the person who proved it (decision 6);
    - every claim's label carried over unchanged, with novelty at most "not found in the works
      searched", so no claim of priority or of being first;
    - nothing private: no agent transcripts, machine paths or account details (they are never
      published; a submission is made by hand from the published page);
    - terms that allow the licences here (CC BY 4.0 for prose, Apache 2.0 for code), checked and
      dated before the first submission to that venue.

    A venue that accepts submissions without review is a copy of the record, not an outside
    confirmation (section 1: a peer-reviewed venue, Mathlib, the problem's author or an
    independent group). Until decided, nothing is submitted anywhere.

## 10. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Overclaiming at scale | One false "new result" damages trust in everything | Deterministic gates; independent review; auditor sampling; corrections process |
| Correlated review errors | Author and reviewer are the same model and share blind spots | Lean where possible; honest labels elsewhere; reviewer rules; a second model or a specialist for key claims; auditor measurements (section 6.6) |
| Calling results discoveries too early | Our own agents cannot judge novelty or significance reliably | Outside confirmation is the only test (section 1) |
| Injection against volunteers' machines | Strangers can write the text workers read | Workers act only on validated task records, with a narrow permission profile (section 6.9) |
| Memory files everyone edits | Conflicts grow with every worker | One file per result; generated ledger (section 6.1) |
| Owner bottleneck | Open participation just lengthens the queue | Safe merging is built before participation opens (roadmap phases 1 and 3); owner actions per result are measured |
| Volume instead of significance | Lean-first rewards what is easiest to verify; a factory can fill a site with special cases that change nothing | Significance and a stop condition recorded per problem, used in scheduling; simulated boredom; outside confirmation sought early (principle 5) |
| Rule sprawl | Each fix adds instructions; long, contradictory skills cost every pass and confuse agents | A size budget and periodic audits of the skills (principle 14) |
| Prompt injection through research material or PRs | Maintainer agents hold privileges | Untrusted-by-default; isolated summarization; narrow permissions; deterministic checks |
| Malicious or careless code from forks | Runs on someone's machine | Sandboxing; no secrets for untrusted code; resource limits |
| Task explosion and low-value work | Burns donated inference | Proposal approval, limits, cost justification, significance over volume |
| Merge races between green PRs | Already happened (2026-11-28) | Merge queue; checks on the exact merge commit |
| GitHub limits | API rate limits, Actions minutes, repo size | Caching, backoff, generated summaries, no large data in Git |
| Provider terms | The whole participation model rests on personal plans; not yet checked | Check before any other participation work (the first open decision; roadmap 0.5) |
| Dual-use research | Some fields can cause harm | Explicit per-field safety rules and human review |
| Platform gaps | The supervisor has only run on Windows; the checks need PowerShell | Principle 8; tests on all three systems; checks in Python (roadmap 0.8, 3.3) |
| Volunteer churn | Workers vanish mid-task | Claim expiry and recovery; progress committed every pass |
| Vanity metrics | Rewards trivial output | Significance-led site and statistics |

## 11. Related projects and what to borrow

| Project | Lesson for this repository |
|---|---|
| **BOINC** (the volunteer-computing platform behind SETI@home and many others) | Work units, redundant computation compared by quorum to catch bad results from untrusted hosts, client-side resource preferences, and credit accounting. A model for section 6.7. |
| **Folding@home** | Volunteers donate compute to one scientific programme; clear public communication of what the computation is for. |
| **Equational Theories Project** (2024, organized by Terence Tao) | Crowdsourced, Lean-verified mathematics at scale through GitHub: claiming, automated checking, and a public dashboard of progress. The closest existing analogue to this factory's human version. |
| **Polymath projects** | Open collaboration on research problems; the value of publishing partial progress and dead ends. |
| **Lean blueprints** (used by the PFR and FLT formalization projects) | A dependency graph of statements linking informal proofs to Lean, showing what is done and what is ready to start. A model for the research graph's view of a programme. |
| **Mathlib's review process** | How a large, distributed Lean project keeps quality: review norms, maintainers, and automation around merging. |
| **Google DeepMind's `formal-conjectures`**, the **OEIS**, the **`teorth/erdosproblems` mirror** | Already used by `/scout` as problem sources. |
| **Kubernetes Prow / Tide**, **GitHub merge queues** | Policy-driven merging by labels, ownership files and required checks, on the exact merge commit. A model for the maintainer role and merge policy. |
| **ReScience C** | Publishing independent reproductions as first-class results. A model for reproduction records. |
| **Zenodo** | DOIs and archival storage for datasets and releases, with GitHub integration. |
| **Model Context Protocol** | A provider-neutral way to expose tools and capabilities to agents; relevant to section 6.4 and non-Claude workers. |

The point of the table: most of the hard parts (untrusted volunteer compute, crowdsourced formal
mathematics, policy-driven merging, reproduction as publication) have working precedents. Borrow
their mechanisms before inventing new ones.
