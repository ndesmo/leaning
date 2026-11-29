"""Pass 21: apply reviewer-loop findings on PR #141 (sha a163ef3). Run from repo root."""
import io, sys
def sub(path, old, new, count=1):
    s = io.open(path, encoding="utf-8").read()
    n = s.count(old)
    if n != count:
        sys.exit("%s: expected %d of %r, found %d" % (path, count, old[:60], n))
    io.open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
FL = "search/smooth-colouring/FINITE_LEVEL.md"
LAB = "[own argument, refereed in passes 6, 12 and 19; not Lean-checked]"
# F2: "proved" -> "argued"
sub(FL, "dilation D (proved in\n   `prime_B_reduction.md` §1", "dilation D (argued in\n   `prime_B_reduction.md` §1")
sub(FL, "Lemma V (proved in\n   `composite_B.md` §1) and Lemma C, which is also **proved** in `composite_B.md` §1",
        "Lemma V (argued in\n   `composite_B.md` §1) and Lemma C, which is also argued in `composite_B.md` §1")
sub(FL, "proved separately in `prime_B_reduction.md` §2–3.", "argued separately in `prime_B_reduction.md` §2–3.")
sub(FL, "   - Dilation D is proved in the note.", "   - Dilation D is argued in the note " + LAB + ".")
# F8: step labels; the pass-19 mathematics referee checked steps 2-4 line by line (REFEREE_MATH.md items 4-6)
sub(FL, "[own argument, refereed in passes 6 and 12]", LAB, count=3)
# F4: label definitions
sub(FL, """Labels used: [own argument, refereed once] means an independent subagent read it and found no error,
but the formal two-reviewer /review has not been run. [numerical: …] says which programs found the
result.""",
"""Labels used: [own argument, refereed in passes 6, 12 and 19; not Lean-checked] means one independent
referee subagent read the argument in passes 6 and 12, and in pass 19 two fresh referees who did not
see the journal (mathematics and claims/evidence, `structure/pass19_review/`) reviewed it; that
pass-19 review followed the /review protocol (two fresh subagents, findings fixed or rebutted, §8)
and is this document's /review. It is not a Lean check. [numerical: …] says which programs found
the result.""")
# F9: p = 5 negative controls
sub(FL, "**no NONE control at p = 5**", "**no unrestricted NONE control at p = 5**")
sub(FL, "- There is no level-wise **negative** control at p = 5 at any level, and none at p = 13.",
        "- There is no unrestricted level-wise **negative** control at p = 5 at any level, and none at p = 13.")
# F7: audit path
A = "search/smooth-colouring/audit_finite_level.py"
sub(A, "import glob, gzip, re, sys\n", "import glob, gzip, os, re, sys\nos.chdir(os.path.dirname(os.path.abspath(__file__)))  # paths below are relative to this file\n")
sub(A, "Run from search/smooth-colouring/:  python audit_finite_level.py", "Run from anywhere:  python search/smooth-colouring/audit_finite_level.py")
# F1, F3: ledger
L = "LEDGER.md"
sub(L, "| SC3 | No periodic colouring of kper's index-p class for n = 195, p ∈ {3, 5, 13} (kper and gtile agree for p = 3) | numerical | search/…/periodic |",
"| SC3 | Early search (pass 1–2): no periodic colouring in kper's index-p class for n = 195, p ∈ {3, 5, 13} (kper and gtile agree for p = 3). Superseded by SC5, which covers these cases with two program families for every p | numerical, superseded by SC5 | search/…/periodic |")
sub(L, "| SC4 | Existence search: periodic tilings with |G| = 585, |B| = 3, all B (310/776 classes NONE, 4 TIMEOUT, rest pending). Only a hit is decisive (Wang–Wang §7) | running | search/…/general |",
"| SC4 | Early existence search: periodic tilings with |G| = 585, |B| = 3 (m_π = 3). Stopped at 310/776 classes NONE, 4 TIMEOUT; superseded by SC5, which excludes m_π = 3 (via (b_1^3) and Theorem 1) | superseded by SC5 | search/…/general |\n"
"| SC5 (#31, PR #141) | Finite levels: every periodic tiling T_195 ⊕ L = Z^44 with [Z^44 : Per(L)] = 195·m has m_π ∉ {1, 3, 9, 27, 81, 5, 25, 125, 13}, π = {3, 5, 13}. Does not settle whether 195 is satisfactory | [numerical: two independent program families], conditional on the reduction [own argument, refereed in passes 6, 12 and 19; not Lean-checked] | search/smooth-colouring/FINITE_LEVEL.md |")
# F5, F6: notes
N = "notes/smooth-colouring.md"
sub(N, "none exists at\n  n = 195 [paper: CCP].", "none exists at\n  n = 195 [paper: CCP Thm 5.1, reporting FP90 (not read)].")
sub(N, "\n## Exploration journal\n", """- **Finite-level negative result (this project, PR #141):** no periodic tiling has
  m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}, π = {3, 5, 13}; see `search/smooth-colouring/FINITE_LEVEL.md`.
  [numerical: two independent program families], conditional on the reduction [own argument,
  refereed in passes 6, 12 and 19; not Lean-checked]. It does not settle 195.

## Exploration journal
""")
print("ok")
