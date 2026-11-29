"""Tests for tools/check_bulk.py.  Run: python -m unittest tools/test_check_bulk.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_bulk as c  # noqa: E402

KB = 1024


class Problems(unittest.TestCase):
    def test_ordinary_pr_passes(self):
        self.assertEqual(c.problems([("A", "search/p/run.py", 0, 4 * KB),
                                     ("M", "notes/p.md", 30 * KB, 34 * KB),
                                     ("A", "search/p/out/cert_m7.txt", 0, 2 * KB),
                                     ("D", "search/p/old.txt", 9 * KB, 0)]), [])

    def test_too_many_files(self):
        rows = [("A", f"search/p/out/{i}.txt", 0, 100) for i in range(c.MAX_FILES + 1)]
        self.assertTrue(any("files" in p for p in c.problems(rows)))

    def test_too_many_bytes(self):
        rows = [("A", f"search/p/{i}.txt", 0, 900 * KB) for i in range(7)]
        self.assertTrue(any("MB (limit" in p for p in c.problems(rows)))

    def test_growth_counts_not_size(self):
        self.assertEqual(c.problems([("M", "LEDGER.md", 900 * KB, 901 * KB)]), [])

    def test_big_file(self):
        self.assertTrue(c.problems([("A", "search/p/big.json", 0, 2 * 1024 * KB)]))

    def test_never_committed(self):
        for path in ("search/p/run.log", "search/p/a.pyc", "search/p/cover_run.exe",
                     "search/p/tmp_review_claims/bad.json", "search/p/__pycache__/x.py",
                     "search/p/temp/x.txt"):
            self.assertTrue(c.problems([("A", path, 0, 10)]), path)
        self.assertEqual(c.problems([("A", "search/p/template.md", 0, 10)]), [])
        self.assertEqual(c.problems([("A", "search/p/tmpl/x.md", 0, 10)]), [])

    def test_deleting_is_always_fine(self):
        rows = [("D", f"search/p/out/{i}.log", 10 * KB, 0) for i in range(5000)]
        self.assertEqual(c.problems(rows), [])


class Hook(unittest.TestCase):
    def test_is_push(self):
        for cmd in ("git push -u origin x", "git -C C:/w/explorer push origin x",
                    "git add -A && git commit -m x && git push", "cd x; git push"):
            self.assertTrue(c.is_push(cmd), cmd)
        for cmd in ("git status", "git pull", "echo git pushed", "gh pr create"):
            self.assertFalse(c.is_push(cmd), cmd)


if __name__ == "__main__":
    unittest.main()
