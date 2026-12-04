"""Tests for tools/lazy_approve.py.  Run: python -m unittest tools/test_lazy_approve.py"""
import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lazy_approve as la  # noqa: E402

NOW = dt.datetime(2026, 12, 5, 12, 0, tzinfo=dt.timezone.utc)
TRUSTED = {"ndesmo"}


def issue(hours_old=60, author="ndesmo", labels=("problem",), created=None):
    when = created or (NOW - dt.timedelta(hours=hours_old))
    return {"number": 1, "author": {"login": author}, "labels": [{"name": l} for l in labels],
            "createdAt": when.isoformat().replace("+00:00", "Z")}


class Due(unittest.TestCase):
    def test_due_after_the_wait(self):
        self.assertTrue(la.due(issue(), NOW, TRUSTED, False))
        self.assertTrue(la.due(issue(labels=("problem", "moonshot")), NOW, TRUSTED, False))
        self.assertFalse(la.due(issue(hours_old=47), NOW, TRUSTED, False))

    def test_objection_and_state(self):
        self.assertFalse(la.due(issue(labels=("problem", "rejected")), NOW, TRUSTED, False))
        self.assertFalse(la.due(issue(labels=("problem", "approved")), NOW, TRUSTED, False))

    def test_only_trusted_authors(self):
        self.assertFalse(la.due(issue(author="stranger"), NOW, TRUSTED, False))
        self.assertTrue(la.due(issue(author="NDesmo"), NOW, TRUSTED, False))

    def test_backlog_and_sub_issues_excluded(self):
        old = issue(created=la.START - dt.timedelta(days=3))
        self.assertFalse(la.due(old, NOW, TRUSTED, False))
        self.assertFalse(la.due(issue(), NOW, TRUSTED, True))



class RelayLabels(unittest.TestCase):
    def filed(self, body, author="leaning-reviewer", labels=()):
        return {"author": {"login": author}, "body": body, "labels": [{"name": l} for l in labels]}

    def test_probe_must_be_merged_and_promising(self):
        body = ("Probe: `prospects/2026-12-03-ndesmo-real-rooted-polytope-fourier.md` "
                "(branch `prospect/ndesmo/2026-12-03`). Part of #150.")
        path = "prospects/2026-12-03-ndesmo-real-rooted-polytope-fourier.md"
        self.assertEqual(la.probe_paths(body), [path])
        self.assertEqual(la.probe_paths("no probe here"), [])
        self.assertIn("not on main", la.probe_problem(path, None))
        self.assertEqual(la.probe_problem(path, "---\nverdict: promising\n---\n"), "")
        self.assertIn("unclear", la.probe_problem(path, "---\nverdict: unclear\n---\n"))
        self.assertIn("missing", la.probe_problem(path, "no front matter"))

    def test_relays_requested_labels(self):
        body = "Text.\n<!-- labels: follow-up, correction -->\n"
        self.assertEqual(la.relay_labels(self.filed(body), "leaning-reviewer"),
                         ["correction", "follow-up"])

    def test_never_approved_moonshot_or_priority(self):
        body = "<!-- labels: approved, moonshot, priority:high, correction -->"
        self.assertEqual(la.relay_labels(self.filed(body), "Leaning-Reviewer"), ["correction"])

    def test_only_the_reviewer_account(self):
        body = "<!-- labels: correction -->"
        self.assertEqual(la.relay_labels(self.filed(body, author="stranger"), "leaning-reviewer"), [])
        self.assertEqual(la.relay_labels(self.filed(body), ""), [])

    def test_skips_labels_already_there(self):
        body = "<!-- labels: follow-up, correction -->"
        self.assertEqual(la.relay_labels(self.filed(body, labels=("follow-up",)), "leaning-reviewer"),
                         ["correction"])
        self.assertEqual(la.relay_labels(self.filed("no marker"), "leaning-reviewer"), [])

if __name__ == "__main__":
    unittest.main()
