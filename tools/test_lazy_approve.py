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


if __name__ == "__main__":
    unittest.main()
