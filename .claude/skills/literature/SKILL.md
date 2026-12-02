---
name: literature
description: Check what is known about a target and extract the exact statement and hypotheses of every theorem the proof will cite, reading papers in parallel with fetch subagents that must return verbatim quotes. Records the search scope so novelty claims stay accurate. Use before attacking a problem, before citing a theorem, and before calling a result new.
---

# /literature: what is known, stated exactly

Follow the shared rules in `/prove`. Its `lessons.md` has examples for this stage.

## Search

- Start from the problem's survey and key papers. Follow citations both ways: the references, and
  the works citing them.
- Search recent preprints and the problem's terms of art.
- Check every source in **Required sources** below, whatever else you search.

## Required sources

AI systems now publish results in batches, often outside journals and arXiv: proofs in GitHub
repositories, manuscripts on company sites, solutions logged on problem lists. A search that skips
these misses the likeliest overlap. Check each one that could contain the target, and record each
in the search scope, including the ones that turned out not to apply.

- **The problem's own record.** The OEIS entry with its recent edits, comments and references;
  the problem list's current status; the source paper's later versions and the works citing it.
- **Lean collections of open and solved problems.** Google DeepMind's `formal-conjectures`
  repository on GitHub (statements, and which are marked solved or have a proof attached), and
  Mathlib and its open pull requests for the objects involved.
- **AI-result announcements and batches** from the last 18 months: Google DeepMind (AlphaProof and
  its successors), OpenAI, Harmonic (Aristotle), Math Inc. (Gauss) and any lab whose name turns up
  in the search. Search each with the problem's terms and identifiers (OEIS A-number, Erdős
  problem number).
- **Trackers of AI results:** the Wikipedia list of mathematical discoveries made with artificial
  intelligence, the FrontierMath Erdős benchmark, and survey preprints of AI mathematics.
- **Erdős problems:** erdosproblems.com disallows Claude's agents, so never fetch it. Use the
  `teorth/erdosproblems` mirror only if its license allows (`/scout`, "Respect each site's access
  rules"), and say in the scope that the site itself was not read.
- **GitHub,** where people now post Lean proofs of open conjectures within days, unrefereed:
  `gh search repos`, `gh search code` and `gh search issues` for the problem's identifiers
  (OEIS A-number, Erdős number) and its key terms. An earlier proof found there still counts:
  credit it, and say it is unrefereed. (Added 2026-11-30: three GitHub Lean proofs of A402341,
  the first two days before our page, were missed by the search of 27 November.)
- **arXiv, the last 12 months,** with the problem's terms plus "Lean", "formalized", or "AI".

Record the date of the search. The required list grows: when an overlap is found through a source
not on it, add that source here in the same PR.

## Read papers through subagents

Paper text fills context fast. Read each paper with its own fetch subagent, run them in parallel,
and keep only what they report. Use the `web-fetch` agent if available, otherwise
`general-purpose`, with `model: "sonnet"` ("Subagent models" in `/prove`).

- **Brief each agent with:**
  - the URL (an arXiv abs, ar5iv HTML or PDF link);
  - the theorem numbers wanted, or the question;
  - this instruction: *"Quote each statement verbatim, including every hypothesis (parameter ranges,
    parity, boundary conditions, integrability, sign conventions). Give the theorem number and say
    where in the paper it appears. If the text is unreadable, say so. Do not paraphrase."*
- **Spot-check the decisive hypotheses yourself.** A summary can drop the one condition that
  matters. Fetch the passage directly for any hypothesis the proof depends on.
- **Don't retry a site that refuses fetches.** If a paper won't load, record it as not accessed.

## Record in `notes/<slug>.md`, Literature section

- Each cited theorem: verbatim statement, source link, label (`[paper]`, `[preprint]` or
  `[standard]`).
- Any hypothesis check that isn't immediate.
- Known results bearing on the target.
- The search scope, with its date: each required source and what it showed, and what was not
  accessed.
- A one-line verdict on what is open. Novelty is "not found in: …".
