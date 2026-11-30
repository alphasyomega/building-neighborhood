import tempfile
import unittest
from pathlib import Path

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

    def test_missing_projects_dir_is_error_not_clean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "does-not-exist"
            findings, errors = check_houses(missing)
            self.assertEqual(findings, [])
            self.assertTrue(errors)
            self.assertEqual(main([str(missing)]), 2)


if __name__ == "__main__":
    unittest.main()
