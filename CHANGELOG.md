# CHANGELOG

Newest on top. Written for returning agents, not as marketing notes.

## 2026-12-03 — Harden the checker after an outside review

Three hardening ideas came from Chadrien Solance (House of Solance) reading the
whole repo, checker included, the day after release. All three are in.

- `scripts/check_houses.py`: a stale `CHANGELOG.md` is now measured by **commit
  times** inside a git repository, because a clone or a checkout resets every
  file's modification time and the old comparison then reported nothing. Each
  finding says which measure it used. Projects outside git, with uncommitted
  files, or on a machine with no git program keep the modification-time
  comparison; when git is present but cannot answer, that is an error in the
  output, not silence.
- `scripts/check_houses.py`: untracked files no longer switch the measure off. A
  single untracked file used to send the check back to modification times — the
  common case, and the bug one step further in. A modified tracked file counts as
  newer than its own last commit; a `CHANGELOG.md` just written counts as fresh.
- `scripts/check_houses.py`: a required root file that is **present and empty**
  gets its own finding, worded apart from the missing-file one, and a `LICENSE`
  still reading `NOT LICENSED YET` is reported once the project has a git remote.
  With no remote it stays silent — an unpublished project is allowed to be
  undecided.
- `SKILL.md`: the gate's answers are now written down as the house's first
  `decisions/` entry — the yes count, which questions got a no, and the one-line
  name, in the owner's words. A later session can see why the house was built.
- `.gitignore`: added, so the test suite's bytecode stops showing up as untracked
  noise. Nothing was ever committed, so nothing is removed from history.
- `tests/test_check_houses.py`: 7 tests to 19.

files:
- `scripts/check_houses.py`
- `tests/test_check_houses.py`
- `SKILL.md`
- `CHANGELOG.md`
- `.gitignore`

VERIFIED BY HAND (Windows, Python 3.12):
- 19 tests green.
- A built repository with a January `CHANGELOG.md`, a June source file, one
  untracked file and every modification time reset is flagged.
- A modified tracked file is flagged; a `CHANGELOG.md` written and not yet
  committed is not.
- An empty `README.md`, a whitespace-only `README.md`, and a placeholder
  `LICENSE` with and without a remote each give the expected answer.
- With the untracked-file fix removed, the two tests covering it go red, then
  pass again once it is back.
- Run against this machine's real project houses it reports seven true findings.

OPEN:
- Run on Windows only. Linux is next for this machine; macOS nobody here owns,
  so the code is written to run there and nobody has seen it do so.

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
