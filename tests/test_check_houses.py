import os
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from scripts.check_houses import check_houses, main


class TestCheckHouses(unittest.TestCase):
    def _git(self, house: Path, *args: str, timestamp: str | None = None) -> None:
        environment = os.environ.copy()
        if timestamp is not None:
            environment["GIT_AUTHOR_DATE"] = timestamp
            environment["GIT_COMMITTER_DATE"] = timestamp
        subprocess.run(
            ["git", *args],
            cwd=house,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=environment,
        )

    def _git_house(self, root: Path, name: str) -> Path:
        house = root / "projects" / name
        house.mkdir(parents=True)
        self._git(house, "init")
        self._git(house, "config", "user.name", "Test User")
        self._git(house, "config", "user.email", "test@example.com")
        return house

    def _parent_git_house(self, root: Path, name: str) -> Path:
        self._git(root, "init")
        self._git(root, "config", "user.name", "Test User")
        self._git(root, "config", "user.email", "test@example.com")
        house = root / "projects" / name
        house.mkdir(parents=True)
        return house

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
            self.assertNotIn("beta: README.md is present and empty at house root", findings)
            self.assertEqual(main([str(root / "projects"), "--index", str(index)]), 1)

    def test_empty_readme_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "empty-readme"
            house.mkdir(parents=True)
            (house / "README.md").write_text("", encoding="utf-8")
            for fname in ("CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertIn("empty-readme: README.md is present and empty at house root", findings)

    def test_whitespace_only_readme_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "blank-readme"
            house.mkdir(parents=True)
            (house / "README.md").write_text(" \n\n", encoding="utf-8")
            for fname in ("CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertIn("blank-readme: README.md is present and empty at house root", findings)

    def test_missing_readme_is_not_reported_as_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = root / "projects" / "missing-readme"
            house.mkdir(parents=True)
            for fname in ("CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertIn("missing-readme: missing README.md at house root", findings)
            self.assertNotIn("missing-readme: README.md is present and empty at house root", findings)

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
                any(
                    "gamma: scripts/app.py is newer than CHANGELOG.md by modification times" in f
                    for f in findings
                ),
                findings,
            )

    def test_newer_committed_work_file_flags_stale_changelog(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "delta")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "app.py").write_text("print('hi')\n", encoding="utf-8")
            self._git(house, "add", "app.py")
            self._git(house, "commit", "-m", "add app", timestamp="2020-01-02T00:00:00+0000")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("delta: app.py is newer than CHANGELOG.md by commit times" in f for f in findings),
                findings,
            )

    def test_placeholder_license_with_remote_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "licensed")
            (house / "README.md").write_text("ok\n", encoding="utf-8")
            (house / "CHANGELOG.md").write_text("ok\n", encoding="utf-8")
            (house / "LICENSE").write_text("NOT LICENSED YET\n", encoding="utf-8")
            self._git(house, "remote", "add", "origin", "https://example.com/licensed.git")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertIn(
                "licensed: LICENSE is still the placeholder while the project is published", findings
            )

    def test_placeholder_license_without_remote_is_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "unpublished")
            (house / "README.md").write_text("ok\n", encoding="utf-8")
            (house / "CHANGELOG.md").write_text("ok\n", encoding="utf-8")
            (house / "LICENSE").write_text("NOT LICENSED YET\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertNotIn(
                "unpublished: LICENSE is still the placeholder while the project is published", findings
            )

    def test_newer_changelog_commit_is_clean_with_matching_mtimes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "epsilon")
            for fname in ("README.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            (house / "app.py").write_text("print('hi')\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
            self._git(house, "add", "CHANGELOG.md")
            self._git(house, "commit", "-m", "add changelog", timestamp="2020-01-02T00:00:00+0000")
            same_time = time.time()
            for path in house.iterdir():
                if path.is_file():
                    os.utime(path, (same_time, same_time))

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertEqual(findings, [])

    def test_untracked_file_does_not_hide_stale_commit_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "theta")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "app.py").write_text("print('hi')\n", encoding="utf-8")
            self._git(house, "add", "app.py")
            self._git(house, "commit", "-m", "add app", timestamp="2020-01-02T00:00:00+0000")
            (house / "scratch.txt").write_text("local\n", encoding="utf-8")
            same_time = time.time()
            for path in house.iterdir():
                if path.is_file():
                    os.utime(path, (same_time, same_time))

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("theta: app.py is newer than CHANGELOG.md by commit times" in f for f in findings),
                findings,
            )

    def test_modified_tracked_file_uses_working_tree_time(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "iota")
            for fname in ("README.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            (house / "app.py").write_text("print('first')\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
            self._git(house, "add", "CHANGELOG.md")
            self._git(house, "commit", "-m", "add changelog", timestamp="2020-01-02T00:00:00+0000")
            (house / "app.py").write_text("print('changed')\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any(
                    "iota: app.py is newer than CHANGELOG.md by a working-tree change with commit times"
                    in finding
                    for finding in findings
                ),
                findings,
            )

    def test_modified_changelog_counts_as_fresh(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "kappa")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "app.py").write_text("print('hi')\n", encoding="utf-8")
            self._git(house, "add", "app.py")
            self._git(house, "commit", "-m", "add app", timestamp="2020-01-02T00:00:00+0000")
            (house / "CHANGELOG.md").write_text("# Changelog\n\nUpdated\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertEqual(findings, [])

    def test_untracked_git_house_uses_modification_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "zeta")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            work = house / "app.py"
            work.write_text("print('hi')\n", encoding="utf-8")
            old = time.time() - 3600
            os.utime(house / "CHANGELOG.md", (old, old))

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("zeta: app.py is newer than CHANGELOG.md by modification times" in f for f in findings),
                findings,
            )

    def test_git_failure_reports_error_and_uses_modification_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "eta")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            work = house / "app.py"
            work.write_text("print('hi')\n", encoding="utf-8")
            old = time.time() - 3600
            os.utime(house / "CHANGELOG.md", (old, old))

            with mock.patch(
                "scripts.check_houses.subprocess.run", side_effect=FileNotFoundError("git missing")
            ):
                findings, errors = check_houses(root / "projects")

            self.assertTrue(any("could not look at commit times for eta" in error for error in errors))
            self.assertTrue(
                any("eta: app.py is newer than CHANGELOG.md by modification times" in f for f in findings),
                findings,
            )

    def test_subfolder_modified_file_is_seen_in_working_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._parent_git_house(root, "subtree-working")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            source = house / "src.py"
            source.write_text("first\n", encoding="utf-8")
            self._git(root, "add", ".")
            self._git(root, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "CHANGELOG.md").write_text("updated\n", encoding="utf-8")
            self._git(root, "add", ".")
            self._git(root, "commit", "-m", "docs", timestamp="2020-01-02T00:00:00+0000")
            source.write_text("changed\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(any("subtree-working: src.py is newer" in finding for finding in findings), findings)

    def test_subfolder_uses_commit_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._parent_git_house(root, "subtree-commits")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            self._git(root, "add", ".")
            self._git(root, "commit", "-m", "docs", timestamp="2020-01-01T00:00:00+0000")
            (house / "src.py").write_text("work\n", encoding="utf-8")
            self._git(root, "add", ".")
            self._git(root, "commit", "-m", "source", timestamp="2020-01-02T00:00:00+0000")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("subtree-commits: src.py is newer than CHANGELOG.md by commit times" in finding for finding in findings),
                findings,
            )

    def test_deleted_tracked_file_uses_its_commit_time(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "deleted")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            source = house / "src.py"
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "docs", timestamp="2020-01-01T00:00:00+0000")
            source.write_text("work\n", encoding="utf-8")
            self._git(house, "add", "src.py")
            self._git(house, "commit", "-m", "source", timestamp="2020-01-02T00:00:00+0000")
            source.unlink()

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("deleted: src.py is newer than CHANGELOG.md by commit times" in finding for finding in findings),
                findings,
            )

    def test_staged_files_without_a_commit_use_modification_times(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "unborn")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            source = house / "src.py"
            source.write_text("work\n", encoding="utf-8")
            self._git(house, "add", ".")
            old = time.time() - 3600
            os.utime(house / "CHANGELOG.md", (old, old))

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(
                any("unborn: src.py is newer than CHANGELOG.md by modification times" in finding for finding in findings),
                findings,
            )

    def test_unidentified_git_directory_reports_remote_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "broken-git")
            (house / "README.md").write_text("ok\n", encoding="utf-8")
            (house / "CHANGELOG.md").write_text("ok\n", encoding="utf-8")
            (house / "LICENSE").write_text("NOT LICENSED YET\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "docs", timestamp="2020-01-01T00:00:00+0000")
            (house / "src.py").write_text("work\n", encoding="utf-8")
            self._git(house, "add", "src.py")
            self._git(house, "commit", "-m", "source", timestamp="2020-01-02T00:00:00+0000")
            (house / ".git" / "HEAD").unlink()

            _, errors = check_houses(root / "projects")

            self.assertTrue(any("could not look at remotes for broken-git" in error for error in errors), errors)

    def test_non_ascii_modified_tracked_file_is_seen(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            house = self._git_house(root, "accented")
            for fname in ("README.md", "CHANGELOG.md", "LICENSE"):
                (house / fname).write_text("ok\n", encoding="utf-8")
            source = house / "canción.py"
            source.write_text("first\n", encoding="utf-8")
            self._git(house, "add", ".")
            self._git(house, "commit", "-m", "initial", timestamp="2020-01-01T00:00:00+0000")
            (house / "CHANGELOG.md").write_text("updated\n", encoding="utf-8")
            self._git(house, "add", "CHANGELOG.md")
            self._git(house, "commit", "-m", "docs", timestamp="2020-01-02T00:00:00+0000")
            source.write_text("changed\n", encoding="utf-8")

            findings, errors = check_houses(root / "projects")

            self.assertEqual(errors, [])
            self.assertTrue(any("accented: canción.py is newer" in finding for finding in findings), findings)


if __name__ == "__main__":
    unittest.main()
