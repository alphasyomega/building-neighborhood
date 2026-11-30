# CHANGELOG

Newest on top. Written for returning agents, not as marketing notes.

## 2026-11-30 — Add standalone `check_houses.py` + tests + public `CHANGELOG.md`

- Added `scripts/check_houses.py`: pure Python standard-library checker (0 AI tokens) that verifies every project house has `README.md`, `CHANGELOG.md`, and `LICENSE` at its root, and optionally checks that each house is listed in `INDEX.md`. Empty subfolders are allowed for idea-stage projects.
- Added `tests/test_check_houses.py`: 6 unit tests covering clean houses, missing files/index rows, substring non-match (`api` vs `rapid`), missing directory, invalid-UTF-8 `INDEX.md`, and simulated `PermissionError` on `os.listdir` (exit code 2 vs 1 vs 0).
- Added this `CHANGELOG.md` so the public repo follows its own standard.

files:
- `scripts/check_houses.py`
- `tests/test_check_houses.py`
- `CHANGELOG.md`
- `README.md`

CLOSED:
- Empty subfolders are allowed in `check_houses.py` (idea-stage projects keep their rooms ready).

OPEN:
- None.
