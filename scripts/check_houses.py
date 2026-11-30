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
import sys
from pathlib import Path

REQUIRED_FILES = ("README.md", "CHANGELOG.md", "LICENSE")
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "runs", ".takano-ordenes"}
DOC_FILES = {"CHANGELOG.md", "README.md", "LICENSE"}
STALE_GRACE_SECONDS = 60.0


def _newest_work_file(house: Path) -> tuple[Path | None, float, list[str]]:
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
                elif req == "CHANGELOG.md":
                    changelog_mtime = rst.st_mtime

        if changelog_mtime is not None:
            newest_path, newest_mtime, walk_errors = _newest_work_file(house)
            errors.extend(walk_errors)
            if newest_path is not None and newest_mtime > changelog_mtime + STALE_GRACE_SECONDS:
                rel = newest_path.relative_to(house).as_posix()
                findings.append(
                    f"{name}: {rel} is newer than CHANGELOG.md — update docs before closing"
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
