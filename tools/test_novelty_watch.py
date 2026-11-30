"""Tests for tools/novelty_watch.py.  Run: python -m unittest tools/test_novelty_watch.py"""
import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import novelty_watch as nw  # noqa: E402

NOW = dt.datetime(2026, 12, 10, 12, 0, tzinfo=dt.timezone.utc)
TRUSTED = {"owner", "leaning-reviewer"}


def comment(slug, days_ago, login="leaning-reviewer", extra=""):
    when = (NOW - dt.timedelta(days=days_ago)).isoformat().replace("+00:00", "Z")
    return {"user": {"login": login}, "created_at": when,
            "body": f"{extra}<!-- novelty-watch slug={slug} -->\nChecked: nothing found."}


class LastChecks(unittest.TestCase):
    def test_latest_trusted_marker_wins(self):
        last = nw.last_checks([comment("a", 9), comment("a", 2), comment("b", 1, login="stranger")],
                              TRUSTED)
        self.assertEqual(set(last), {"a"})
        self.assertEqual(last["a"], NOW - dt.timedelta(days=2))

    def test_marker_must_be_the_first_line(self):
        quoted = comment("a", 1, extra="See the last check:\n")
        self.assertEqual(nw.last_checks([quoted], TRUSTED), {})

    def test_logins_compare_case_insensitively(self):
        self.assertIn("a", nw.last_checks([comment("a", 1, login="Owner")], TRUSTED))


class Due(unittest.TestCase):
    def test_never_checked_first(self):
        last = {"a": NOW - dt.timedelta(days=30)}
        self.assertEqual(nw.due(["a", "b"], last, NOW), ("b", None))

    def test_oldest_stale_page(self):
        last = {"a": NOW - dt.timedelta(days=8), "b": NOW - dt.timedelta(days=12)}
        self.assertEqual(nw.due(["a", "b"], last, NOW)[0], "b")

    def test_nothing_due_within_a_week(self):
        last = {"a": NOW - dt.timedelta(days=6), "b": NOW - dt.timedelta(days=1)}
        self.assertEqual(nw.due(["a", "b"], last, NOW), (None, None))


class Pages(unittest.TestCase):
    def test_only_page_folders(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name in ("assets", "page-one", "draft"):
                (root / name).mkdir()
            (root / "assets" / "index.html").write_text("x")
            (root / "page-one" / "index.html").write_text("x")
            (root / "index.html").write_text("x")
            self.assertEqual(nw.pages(root), ["page-one"])


if __name__ == "__main__":
    unittest.main()
