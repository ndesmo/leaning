"""Tests for tools/merge_policy.py.  Run: python -m unittest tools/test_merge_policy.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge_policy as m  # noqa: E402

HEAD = "a" * 40
BOT = "leaning-reviewer"


def review(login=BOT, sha=HEAD[:7], verdict="No blocking findings.", at="2026-11-29T10:00:00Z"):
    return {"author": {"login": login}, "createdAt": at,
            "body": f"<!-- reviewer-loop sha={sha} -->\n**Verdict: {verdict}**\n..."}


def pr(**over):
    p = {"number": 1, "isDraft": False, "mergeable": "MERGEABLE", "headRefOid": HEAD,
         "statusCheckRollup": [{"name": "lean", "conclusion": "SUCCESS"}],
         "files": [{"path": "notes/p.md"}, {"path": "LEDGER.md"},
                   {"path": "halfline_lt/Proofs/X.lean"}],
         "comments": [review()]}
    p.update(over)
    return p


class Policy(unittest.TestCase):
    def test_eligible(self):
        self.assertEqual(m.reasons_not(pr(), BOT, []), [])

    def test_only_the_reviewer_identity_counts(self):
        self.assertTrue(m.reasons_not(pr(comments=[review(login="ndesmo")]), BOT, []))
        self.assertTrue(m.reasons_not(pr(comments=[]), BOT, []))

    def test_review_must_be_for_the_head_and_clean(self):
        self.assertTrue(m.reasons_not(pr(comments=[review(sha="b" * 7)]), BOT, []))
        self.assertTrue(m.reasons_not(pr(comments=[review(verdict="1 blocking finding")]), BOT, []))
        newer_bad = [review(), review(verdict="2 blocking findings", at="2026-11-29T11:00:00Z")]
        self.assertTrue(m.reasons_not(pr(comments=newer_bad), BOT, []))

    def test_checks(self):
        self.assertTrue(m.reasons_not(pr(statusCheckRollup=[]), BOT, []))
        self.assertTrue(m.reasons_not(pr(statusCheckRollup=[{"conclusion": "FAILURE"}]), BOT, []))
        self.assertTrue(m.reasons_not(pr(statusCheckRollup=[{"status": "IN_PROGRESS"}]), BOT, []))

    def test_paths_the_owner_merges(self):
        for path in (".claude/skills/x/SKILL.md", "tools/agents.py",
                     ".github/workflows/lean.yml", "VISION.md", "README.md",
                     "halfline_lt/lakefile.lean", "halfline_lt/lean-toolchain"):
            self.assertTrue(m.reasons_not(pr(files=[{"path": path}]), BOT, []), path)

    def test_pages_and_deploy(self):
        page = pr(files=[{"path": "docs/p/index.html"}, {"path": "notes/p.md"}])
        self.assertEqual(m.reasons_not(page, BOT, []), [])
        self.assertTrue(m.needs_deploy(page))
        self.assertTrue(m.needs_deploy(pr()))               # Lean changes the popups
        self.assertFalse(m.needs_deploy(pr(files=[{"path": "notes/p.md"}])))

    def test_state(self):
        self.assertTrue(m.reasons_not(pr(isDraft=True), BOT, []))
        self.assertTrue(m.reasons_not(pr(mergeable="CONFLICTING"), BOT, []))
        self.assertTrue(m.reasons_not(pr(), BOT, ["adds 400 files"]))

    def test_up_to_date_required(self):
        self.assertEqual(m.reasons_not(pr(), BOT, [], behind=True), [m.BEHIND])

    def test_review_survives_a_merge_of_main(self):
        older = pr(comments=[review(sha="b" * 7)])
        self.assertTrue(m.reasons_not(older, BOT, []))
        self.assertEqual(m.reasons_not(older, BOT, [], same_change=lambda r, h: True), [])
        self.assertTrue(m.reasons_not(older, BOT, [], same_change=lambda r, h: False))

    def test_fix_findings(self):
        body = ("<!-- reviewer-loop sha=abc1234 -->\n**Verdict: No blocking findings** (2 FIX).\n\n"
                "**Findings**\n\n"
                "1. `README.md`, OC6 row. It still says one certificate is [Lean].\n"
                "   **FIX.** Bring the row in line with `LEDGER.md`.\n"
                "2. `notes/x.md`: a typo. **MINOR.** Fixed wording suggested.\n"
                "3. The script is not described. **FIX.** Add a line.\n\n"
                "**Checks:** CI passed; statements match.\n")
        got = m.fix_findings(body)
        self.assertEqual(len(got), 2)
        self.assertTrue(got[0].startswith("1. `README.md`") and "Bring the row" in got[0])
        self.assertTrue(got[1].startswith("3. The script") and "Checks" not in got[1])
        self.assertEqual(m.fix_findings("**Verdict: No blocking findings**\n1. Fine. **MINOR.**"), [])
        title, text = m.fix_issue({"number": 308, "title": "fast check"}, got)
        self.assertIn("#308", title)
        self.assertIn("Bring the row", text)
        self.assertIn("Add a line", text)

    def test_settle_mergeable(self):
        calls = []
        real = m.gh
        m.gh = lambda *a: calls.append(a) or '{"mergeable": "MERGEABLE"}'
        try:
            p = pr(mergeable="UNKNOWN")
            m.settle_mergeable(p, wait=0)
            self.assertEqual(p["mergeable"], "MERGEABLE")
            self.assertEqual(len(calls), 1)
            q = pr()
            m.settle_mergeable(q, wait=0)
            self.assertEqual(len(calls), 1)               # already known: no call
        finally:
            m.gh = real


if __name__ == "__main__":
    unittest.main()
