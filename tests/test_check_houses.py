import os
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from scripts.check_houses import check_houses, main


class TestCheckHouses(unittest.TestCase):
    def test_clean_house_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "alpha"
            house.mkdir(parents=True)
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            # Empty subfolders are allowed (idea-stage projects)
            (house / "tests").mkdir()
            index = root / "INDEX.md"
            index.write_text("| alpha | active |\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects", index)
            self.assertEqual(errors, [])
            self.assertEqual(findings, [])
            self.assertEqual(main([str(root / "projects"), "--index", str(index)]), 0)

    def test_missing_files_and_index_row_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "beta"
            house.mkdir(parents=True)
            (house / "README.md").write_text("ok\n", encoding="utf-8")
            index = root / "INDEX.md"
            index.write_text("| alpha | active |\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects", index)
            self.assertEqual(errors, [])
            self.assertIn("beta: missing CHANGELOG.md at house root", findings)
            self.assertIn("beta: missing LICENSE at house root", findings)
            self.assertIn("beta: not listed in INDEX.md", findings)
            self.assertEqual(main([str(root / "projects"), "--index", str(index)]), 1)

    def test_index_match_does_not_false_positive_on_substring(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "api"
            house.mkdir(parents=True)
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            index = root / "INDEX.md"
            index.write_text("| rapid-tool | active |\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects", index)
            self.assertEqual(errors, [])
            self.assertIn("api: not listed in INDEX.md", findings)

    def test_missing_projects_dir_is_error_not_clean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "does-not-exist"
            findings, errors = check_houses(missing)
            self.assertEqual(findings, [])
            self.assertTrue(errors)
            self.assertEqual(main([str(missing)]), 2)

    def test_invalid_utf8_index_is_error_not_crash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "projects").mkdir()
            index = root / "INDEX.md"
            index.write_bytes(b"\xff\xfe\x00invalid")

            findings, errors = check_houses(root / "projects", index)
            self.assertEqual(findings, [])
            self.assertTrue(errors)
            self.assertEqual(main([str(root / "projects"), "--index", str(index)]), 2)

    def test_unreadable_projects_dir_is_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pdir = root / "projects"
            pdir.mkdir()
            with mock.patch("scripts.check_houses.os.listdir", side_effect=PermissionError("denied")):
                findings, errors = check_houses(pdir)
            self.assertEqual(findings, [])
            self.assertTrue(errors)

    def test_newer_work_file_flags_stale_changelog(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "gamma"
            (house / "scripts").mkdir(parents=True)
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            work = house / "scripts" / "app.py"
            work.write_text("print('hi')\n", encoding="utf-8")
            old = time.time() - 3600
            os.utime(house / "CHANGELOG.md", (old, old))

            findings, errors = check_houses(root / "projects")
            self.assertEqual(errors, [])
            self.assertTrue(
                any("gamma: scripts/app.py is newer than CHANGELOG.md" in f for f in findings),
                findings,
            )


if __name__ == "__main__":
    unittest.main()
