#!/usr/bin/env python3
"""Check project houses against the building-neighborhood basics.

Pure Python standard library, zero AI tokens. Checks every non-hidden project
directory for required root files (README.md, CHANGELOG.md, LICENSE) and an
entry in INDEX.md. Empty subfolders are allowed (idea-stage projects keep
their rooms ready).
"""

from __future__ import annotations

import argparse
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

REQUIRED_FILES = ("README.md", "CHANGELOG.md", "LICENSE")
SKIP_DIRS = {"__pycache__", "node_modules", ".venv", "venv", "runs"}
DOC_FILES = {"CHANGELOG.md", "README.md", "LICENSE"}
STALE_GRACE_SECONDS = 60.0


def _newest_work_file(
    house: Path, only_paths: set[Path] | None = None
) -> tuple[Path | None, float, list[str]]:
    """Return (newest_path, newest_mtime, errors) for non-doc files inside a house."""
    newest_path: Path | None = None
    newest_mtime = 0.0
    errors: list[str] = []

    def _on_walk_error(exc: OSError) -> None:
        errors.append(f"could not look: cannot walk {exc.filename or house}: {exc}")

    for dirpath, dirnames, filenames in os.walk(house, onerror=_on_walk_error):
        dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in SKIP_DIRS]
        rel_dir = Path(dirpath).relative_to(house)
        for fname in filenames:
            if fname.startswith("."):
                continue
            if rel_dir == Path(".") and fname in DOC_FILES:
                continue
            relative_path = rel_dir / fname
            if only_paths is not None and relative_path not in only_paths:
                continue
            fpath = Path(dirpath) / fname
            try:
                mtime = fpath.stat().st_mtime
            except OSError as exc:
                errors.append(f"could not look: cannot stat {fpath}: {exc}")
                continue
            if mtime > newest_mtime:
                newest_mtime = mtime
                newest_path = fpath
    return newest_path, newest_mtime, errors


def _run_git(house: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=house,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def _newest_committed_work_file(
    house: Path,
) -> tuple[Path | None, float | None, float | None, str | None, set[Path], str | None]:
    """Return commit times for CHANGELOG.md and the newest tracked work file."""
    def has_git_directory() -> bool:
        return any((parent / ".git").exists() for parent in (house, *house.parents))

    try:
        repository = _run_git(house, ["rev-parse", "--is-inside-work-tree"])
    except OSError as exc:
        error = f"could not run git: {exc}" if has_git_directory() else None
        return None, None, None, None, set(), error
    if repository.returncode != 0 or repository.stdout.strip() != "true":
        error = "git could not identify the repository" if has_git_directory() else None
        return None, None, None, None, set(), error

    head = _run_git(house, ["rev-parse", "--verify", "HEAD"])
    if head.returncode != 0:
        return None, None, None, None, set(), None

    prefix_result = _run_git(house, ["rev-parse", "--show-prefix"])
    if prefix_result.returncode != 0:
        return None, None, None, None, set(), prefix_result.stderr.strip() or "git rev-parse failed"
    prefix = Path(prefix_result.stdout.strip())

    listed = _run_git(house, ["ls-files", "-z"])
    if listed.returncode != 0:
        return None, None, None, None, set(), listed.stderr.strip() or "git ls-files failed"
    status = _run_git(house, ["status", "--porcelain", "-z", "--untracked-files=all"])
    if status.returncode != 0:
        return None, None, None, None, set(), status.stderr.strip() or "git status failed"
    untracked_paths: set[Path] = set()
    modified_paths: set[Path] = set()
    deleted_paths: set[Path] = set()
    records = [record for record in status.stdout.split("\0") if record]
    index = 0
    while index < len(records):
        record = records[index]
        state = record[:2]
        path_text = record[3:]
        if "R" in state or "C" in state:
            index += 1
            if index >= len(records):
                return None, None, None, None, set(), "git status returned an incomplete rename or copy"
            path_text = records[index]
        repo_path = Path(path_text)
        try:
            path = repo_path.relative_to(prefix) if prefix != Path(".") else repo_path
        except ValueError:
            index += 1
            continue
        if state == "??":
            untracked_paths.add(path)
        else:
            modified_paths.add(path)
            if "D" in state:
                deleted_paths.add(path)
        index += 1
    tracked_files = [Path(path) for path in listed.stdout.split("\0") if path]
    if Path("CHANGELOG.md") not in tracked_files:
        return None, None, None, None, untracked_paths, None

    work_files = [
        path
        for path in tracked_files
        if not (path.parent == Path(".") and path.name in DOC_FILES)
    ]
    if not work_files:
        return None, None, None, None, untracked_paths, None

    def last_commit(path: Path) -> tuple[float | None, str | None]:
        result = _run_git(house, ["log", "-1", "--format=%ct", "--", path.as_posix()])
        if result.returncode != 0:
            return None, result.stderr.strip() or f"git log failed for {path.as_posix()}"
        timestamp = result.stdout.strip()
        if not timestamp:
            return None, None
        try:
            return float(timestamp), None
        except ValueError:
            return None, f"git returned an invalid commit time for {path.as_posix()}"

    changelog_time, error = last_commit(Path("CHANGELOG.md"))
    if error is not None or changelog_time is None:
        return None, None, None, None, untracked_paths, error
    if Path("CHANGELOG.md") in modified_paths and Path("CHANGELOG.md") not in deleted_paths:
        try:
            changelog_time = (house / "CHANGELOG.md").stat().st_mtime
        except OSError as exc:
            return None, None, None, None, untracked_paths, f"cannot stat CHANGELOG.md: {exc}"

    newest_path: Path | None = None
    newest_time: float | None = None
    comparison = "commit times"
    for path in work_files:
        timestamp, error = last_commit(path)
        if error is not None:
            return None, None, None, None, untracked_paths, error
        if path in modified_paths and path not in deleted_paths:
            try:
                timestamp = (house / path).stat().st_mtime
            except OSError as exc:
                return None, None, None, None, untracked_paths, f"cannot stat {path}: {exc}"
            path_comparison = "a working-tree change with commit times"
        else:
            path_comparison = "commit times"
        if timestamp is not None and (newest_time is None or timestamp > newest_time):
            newest_path = path
            newest_time = timestamp
            comparison = path_comparison
    return newest_path, newest_time, changelog_time, comparison, untracked_paths, None


def _has_git_remote(house: Path) -> tuple[bool, str | None]:
    def has_git_directory() -> bool:
        return any((parent / ".git").exists() for parent in (house, *house.parents))

    try:
        repository = _run_git(house, ["rev-parse", "--is-inside-work-tree"])
    except OSError as exc:
        error = f"could not run git: {exc}" if has_git_directory() else None
        return False, error
    if repository.returncode != 0 or repository.stdout.strip() != "true":
        error = "git could not identify the repository" if has_git_directory() else None
        return False, error

    result = _run_git(house, ["remote"])
    if result.returncode != 0:
        return False, result.stderr.strip() or "git remote failed"
    return bool(result.stdout.strip()), None


def _index_has_project(index_text: str, name: str) -> bool:
    """Match project name as a standalone identifier, not inside another word."""
    variants = {name.lower(), name.lower().replace("-", "_")}
    for variant in variants:
        pattern = rf"(?<![a-z0-9_-]){re.escape(variant)}(?![a-z0-9_-])"
        if re.search(pattern, index_text):
            return True
    return False


def check_houses(
    projects_dir: Path,
    index_path: Path | None = None,
    required_files: tuple[str, ...] = REQUIRED_FILES,
) -> tuple[list[str], list[str]]:
    """Return (findings, errors).

    Errors mean the checker could not look (missing folder, permission error,
    unreadable or invalid-UTF-8 index). Findings mean the checker looked and
    found something missing.
    """
    errors: list[str] = []
    findings: list[str] = []

    try:
        st = projects_dir.stat()
    except FileNotFoundError:
        errors.append(f"could not look: projects folder does not exist: {projects_dir}")
        return findings, errors
    except OSError as exc:
        errors.append(f"could not look: cannot access {projects_dir}: {exc}")
        return findings, errors

    if not stat.S_ISDIR(st.st_mode):
        errors.append(f"could not look: projects path is not a directory: {projects_dir}")
        return findings, errors

    index_text: str | None = None
    if index_path is not None:
        try:
            index_text = index_path.read_text(encoding="utf-8").lower()
        except FileNotFoundError:
            errors.append(f"could not look: index file does not exist: {index_path}")
        except (OSError, UnicodeError) as exc:
            errors.append(f"could not look: failed to read index {index_path}: {exc}")

    try:
        entries = sorted(os.listdir(projects_dir))
    except OSError as exc:
        errors.append(f"could not look: failed to list {projects_dir}: {exc}")
        return findings, errors

    for name in entries:
        if name.startswith("."):
            continue
        house = projects_dir / name
        try:
            hst = house.stat()
        except OSError as exc:
            errors.append(f"could not look: cannot access {house}: {exc}")
            continue
        if not stat.S_ISDIR(hst.st_mode):
            continue

        changelog_mtime: float | None = None
        license_text: str | None = None
        for req in required_files:
            req_path = house / req
            try:
                rst = req_path.stat()
            except FileNotFoundError:
                findings.append(f"{name}: missing {req} at house root")
            except OSError as exc:
                errors.append(f"could not look: cannot access {req_path}: {exc}")
            else:
                if not stat.S_ISREG(rst.st_mode):
                    findings.append(f"{name}: missing {req} at house root")
                    continue
                if req == "CHANGELOG.md":
                    changelog_mtime = rst.st_mtime
                try:
                    text = req_path.read_text(encoding="utf-8")
                except (OSError, UnicodeError) as exc:
                    errors.append(f"could not look: failed to read {req_path}: {exc}")
                    continue
                if not text.strip():
                    findings.append(f"{name}: {req} is present and empty at house root")
                if req == "LICENSE":
                    license_text = text

        if license_text is not None and "NOT LICENSED YET" in license_text:
            has_remote, remote_error = _has_git_remote(house)
            if remote_error is not None:
                errors.append(f"could not look at remotes for {name}: {remote_error}")
            elif has_remote:
                findings.append(f"{name}: LICENSE is still the placeholder while the project is published")

        if changelog_mtime is not None:
            committed_path, committed_time, changelog_commit_time, comparison, untracked_paths, git_error = (
                _newest_committed_work_file(house)
            )
            if git_error is not None:
                errors.append(f"could not look at commit times for {name}: {git_error}")

            if committed_path is not None and committed_time is not None and changelog_commit_time is not None:
                if committed_time > changelog_commit_time:
                    findings.append(
                        f"{name}: {committed_path.as_posix()} is newer than CHANGELOG.md by {comparison} — "
                        "update docs before closing"
                    )
            if committed_path is None:
                newest_path, newest_mtime, walk_errors = _newest_work_file(house)
                errors.extend(walk_errors)
                if newest_path is not None and newest_mtime > changelog_mtime + STALE_GRACE_SECONDS:
                    rel = newest_path.relative_to(house).as_posix()
                    findings.append(
                        f"{name}: {rel} is newer than CHANGELOG.md by modification times — "
                        "update docs before closing"
                    )
            elif untracked_paths:
                newest_path, newest_mtime, walk_errors = _newest_work_file(house, untracked_paths)
                errors.extend(walk_errors)
                if newest_path is not None and newest_mtime > changelog_mtime + STALE_GRACE_SECONDS:
                    rel = newest_path.relative_to(house).as_posix()
                    findings.append(
                        f"{name}: {rel} is newer than CHANGELOG.md by modification times — "
                        "update docs before closing"
                    )

        if index_text is not None and not _index_has_project(index_text, name):
            findings.append(f"{name}: not listed in {index_path.name}")

    return findings, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check project houses for required root files and INDEX.md rows."
    )
    parser.add_argument("projects_dir", type=Path, help="Folder containing project houses")
    parser.add_argument(
        "--index",
        type=Path,
        default=None,
        help="Optional INDEX.md (or DIRECTORIO.md) to verify each project is listed",
    )
    args = parser.parse_args(argv)

    findings, errors = check_houses(args.projects_dir, args.index)

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    for item in findings:
        print(f"FINDING: {item}")

    if errors:
        return 2
    if findings:
        return 1
    print("OK: all project houses pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
