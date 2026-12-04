"""Tests for tools/boredom.py.  Run: python -m unittest tools/test_boredom.py"""
import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boredom as b  # noqa: E402

NOW = dt.datetime(2026, 11, 29, 12, 0, tzinfo=dt.timezone.utc)


def days_ago(d: float) -> dt.datetime:
    return NOW - dt.timedelta(days=d)


class Score(unittest.TestCase):
    def test_fresh_target_is_not_boring(self):
        self.assertEqual(b.score([], "author", NOW), 0)

    def test_units_add_up_and_yield_weighs_less(self):
        self.assertEqual(b.score([(NOW, False)] * 3, "author", NOW), 3.0)
        self.assertEqual(b.score([(NOW, True)] * 3, "author", NOW), 1.8)
        self.assertLess(b.score([(NOW, True)] * 3, "explorer", NOW),
                        b.score([(NOW, True)] * 3, "author", NOW))

    def test_rest_restores_interest(self):
        self.assertEqual(b.score([(days_ago(b.HALF_LIFE_DAYS), False)], "author", NOW), 0.5)
        self.assertLess(b.score([(days_ago(30), False)] * 3, "author", NOW), 0.1)

    def test_productive_work_still_bores_eventually(self):
        self.assertGreaterEqual(b.score([(days_ago(i * 0.3), True) for i in range(6)], "author", NOW),
                                b.BORED)

    def test_three_dry_passes_bore_the_explorer(self):
        # Journal entries are dated at noon; checked in the evening, on separate days, the decayed
        # score is under the threshold, but three dry entries in a row are still BORED.
        evening = NOW + dt.timedelta(hours=11)
        units = [(days_ago(d), False) for d in (2, 1, 0)]
        self.assertLess(b.score(units, "explorer", evening), b.BORED)
        self.assertTrue(b.is_bored(units, "explorer", evening))
        self.assertFalse(b.is_bored([(days_ago(d), True) for d in (2, 1, 0)], "explorer", evening))
        self.assertFalse(b.is_bored([(days_ago(2), False), (days_ago(1), False), (NOW, True)],
                                    "explorer", evening))

    def test_dry_run_order_is_by_time(self):
        units = [(NOW, False), (days_ago(3), True), (days_ago(1), False), (days_ago(2), False)]
        self.assertTrue(b.dry_run(units, NOW))

    def test_rest_clears_a_dry_run(self):
        old = [(days_ago(d), False) for d in (62, 61, 60)]
        self.assertFalse(b.is_bored(old, "author", NOW))
        recent = [(days_ago(d), False) for d in (6, 5, 4)]
        self.assertTrue(b.dry_run(recent, NOW))
        self.assertFalse(b.dry_run(recent, NOW + dt.timedelta(days=2)))


class Records(unittest.TestCase):
    def test_parse_yield(self):
        self.assertTrue(b.parse_yield("text\nYield: yes\n"))
        self.assertFalse(b.parse_yield("- **Yield:** no"))
        self.assertIsNone(b.parse_yield("no marker here"))

    def test_pr_yield_defaults(self):
        self.assertTrue(b.pr_yield({"state": "MERGED", "body": ""}))
        self.assertTrue(b.pr_yield({"state": "OPEN", "body": ""}))
        self.assertFalse(b.pr_yield({"state": "CLOSED", "body": ""}))
        self.assertFalse(b.pr_yield({"state": "MERGED", "body": "Yield: no"}))

    def test_refs(self):
        self.assertEqual(b.pr_refs({"body": "Closes #125. Part of #21.", "title": "x (#9)"}), [125, 21])
        self.assertEqual(b.pr_refs({"body": "nothing", "title": "P1 Lean (#142): A7.8"}), [142])

    def test_author_branches(self):
        self.assertTrue(b.is_author_branch("agent/Ada/wcs-page", "ada"))
        self.assertFalse(b.is_author_branch("agent/ada/lean-wcs", "ada"))
        self.assertFalse(b.is_author_branch("agent/bob/wcs", "ada"))
        self.assertFalse(b.is_author_branch("explore/p11", "ada"))

    def test_author_units_map_to_problems(self):
        prs = [{"headRefName": "agent/ada/a", "body": "Closes #125. Part of #21.", "state": "MERGED",
                "createdAt": "2026-11-29T10:00:00Z"},
               {"headRefName": "agent/ada/lean-x", "body": "Closes #142", "state": "MERGED",
                "createdAt": "2026-11-29T10:00:00Z"},
               {"headRefName": "agent/ada/b", "body": "Part of #23\nYield: no", "state": "OPEN",
                "createdAt": "2026-11-28T10:00:00Z"}]
        parents = {125: 21, 21: 21, 23: 23, 142: 21}
        units = b.author_units(prs, "ada", parents.get)
        self.assertEqual(len(units[21]), 1)        # one PR, counted once for its problem
        self.assertEqual(units[23][0][1], False)
        self.assertNotIn(142, units)

    def test_journal(self):
        text = ("## Exploration journal\n### 2026-11-27: pass 1\nstuff\nYield: yes\n"
                "### 2026-11-28: pass 2\nstuff\n### 2026-11-29: pass 3\nYield: no\n")
        units = b.journal_units(text)
        self.assertEqual([y for _, y in units], [True, False, False])
        self.assertEqual(units[0][0].date(), dt.date(2026, 11, 27))


class Rank(unittest.TestCase):
    def test_bored_falls_behind_within_its_priority(self):
        problems = [{"number": 21, "title": "P1", "labels": ["priority:high"]},
                    {"number": 24, "title": "P4", "labels": ["priority:high"]},
                    {"number": 25, "title": "P5", "labels": ["priority:normal"]}]
        units = {21: [(NOW, False)] * 4}
        order = [r["number"] for r in b.rank(problems, units, "author", NOW)]
        self.assertEqual(order, [24, 21, 25])     # priority still comes first
        self.assertTrue(b.rank(problems, units, "author", NOW)[1]["bored"])

    def test_focus_is_bored_only_by_a_dry_run(self):
        busy = [(NOW - dt.timedelta(hours=h), True) for h in range(8)]       # productive, score > BORED
        self.assertTrue(b.is_bored(busy, "author", NOW))
        self.assertFalse(b.is_bored(busy, "author", NOW, focus=True))
        dry = busy + [(NOW + dt.timedelta(minutes=m), False) for m in (1, 2, 3)]
        self.assertTrue(b.is_bored(dry, "author", NOW + dt.timedelta(minutes=4), focus=True))
        problems = [{"number": 312, "title": "Map", "labels": ["focus"]}]
        row = b.rank(problems, {312: busy}, "author", NOW)[0]
        self.assertTrue(row["focus"])
        self.assertFalse(row["bored"])


if __name__ == "__main__":
    unittest.main()
