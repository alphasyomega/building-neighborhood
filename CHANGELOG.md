# CHANGELOG

Newest on top. Written for returning agents, not as marketing notes.

## 2026-11-30 — Add standalone `check_houses.py` + tests + public `CHANGELOG.md` + trimmed `SKILL.md`

- Added `scripts/check_houses.py`: pure Python standard-library checker (0 AI tokens) that verifies every project house has `README.md`, `CHANGELOG.md`, and `LICENSE` at its root, checks `INDEX.md` whole-word match, and flags when work files are newer than `CHANGELOG.md`. Empty subfolders are allowed for idea-stage projects.
- Added `tests/test_check_houses.py`: 7 unit tests covering clean houses, missing files/index rows, substring non-match (`api` vs `rapid`), missing directory, invalid-UTF-8 `INDEX.md`, simulated `PermissionError` on `os.listdir`, and stale `CHANGELOG.md` detection (exit code 2 vs 1 vs 0).
- Redesigned `README.md` using `templates/PUBLIC_README.md` (multi-agent support, two Mermaid diagrams, copy-pasteable self-test, ✅/❌ limits table, updated credits).
- Trimmed `SKILL.md` from 153 to ~100 lines (removed duplicate template list & redundant paragraph, made paths agent-agnostic, wired `check_houses.py` into `UPDATE EVERYTHING BEFORE CLOSING`).
- Updated `CREDITS.md` to credit `alphasyomega`, Claude, and Gemini.

files:
- `scripts/check_houses.py`
- `tests/test_check_houses.py`
- `CHANGELOG.md`
- `README.md`
- `SKILL.md`
- `CREDITS.md`

CLOSED:
- Empty subfolders are allowed in `check_houses.py` (idea-stage projects keep their rooms ready).

OPEN:
- None.
