#!/usr/bin/env python3
"""Check project houses against the building-neighborhood basics.

Pure Python standard library, zero AI tokens. Checks each project directory for
required root files (README.md, CHANGELOG.md, LICENSE) and an entry in INDEX.md.
Empty subfolders are allowed (idea-stage projects keep their rooms ready).
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

REQUIRED_FILES = ("README.md", "CHANGELOG.md", "LICENSE")


def check_houses(
    projects_dir: Path,
    index_path: Path | None = None,
    required_files: tuple[str, ...] = REQUIRED_FILES,
) -> tuple[list[str], list[str]]:
    """Return (findings, errors).

    Errors mean the checker could not look (missing folder, unreadable index).
    Findings mean the checker looked and found something missing.
    """
    errors: list[str] = []
    findings: list[str] = []

    if not projects_dir.exists():
        errors.append(f"could not look: projects folder does not exist: {projects_dir}")
        return findings, errors
    if not projects_dir.is_dir():
        errors.append(f"could not look: projects path is not a directory: {projects_dir}")
        return findings, errors

    index_text: str | None = None
    if index_path is not None:
        if not index_path.exists():
            errors.append(f"could not look: index file does not exist: {index_path}")
        else:
            try:
                index_text = index_path.read_text(encoding="utf-8").lower()
            except OSError as exc:
                errors.append(f"could not look: failed to read index {index_path}: {exc}")

    try:
        entries = sorted(os.listdir(projects_dir))
    except OSError as exc:
        errors.append(f"could not look: failed to list {projects_dir}: {exc}")
        return findings, errors

    for name in entries:
        if name.startswith(".") or name.endswith("-public"):
            continue
        house = projects_dir / name
        if not house.is_dir():
            continue

        for req in required_files:
            if not (house / req).is_file():
                findings.append(f"{name}: missing {req} at house root")

        if index_text is not None:
            needle = name.lower()
            alt = needle.replace("-", "_")
            if needle not in index_text and alt not in index_text:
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
