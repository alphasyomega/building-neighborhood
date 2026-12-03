# CHANGELOG

Newest on top. Written for returning agents, not as marketing notes.

## 2026-12-03 (second round) — A whole-repository review before pushing

The five commits of the first round were held back and the whole repository was
sent to Gemini 4 Neon (Medium) to read and run — not only the diff. Eleven
findings came back; five of the six about git were reproduced by hand before any
code was touched, and the worst was a false negative in the most common layout.

- `scripts/check_houses.py`: **a project living as a subfolder of a larger
  repository had every working-tree change invisible.** `git ls-files` answers
  relative to the project and `git status` relative to the repository root, so
  the two sets never matched. Measured: such a project with its `CHANGELOG.md`
  committed last and a modified uncommitted source file reported
  `OK: all project houses pass`; the same project as its own repository reported
  the finding. Paths are now brought into one frame with `rev-parse
  --show-prefix`.
- `scripts/check_houses.py`: a tracked file deleted from the working tree was
  stat'ed and aborted the whole house with exit 2. Its time now comes from its
  last commit.
- `scripts/check_houses.py`: a repository with files staged and no commit yet
  exited 2 — **the state of every project this skill has just built.** It now
  falls back to modification times with no error.
- `scripts/check_houses.py`: status output is read NUL-separated, so a path
  holding a non-ASCII character matches its file on disk instead of arriving
  quoted and escaped; rename records take their destination.
- `scripts/check_houses.py`: a failing `rev-parse` inside a git directory
  reported "no remote", turning "could not look" into "the placeholder licence is
  fine". Both git helpers report it as an error now.
- `scripts/check_houses.py`: git's output is decoded with replacement, so a
  localized message in another encoding cannot stop the checker.
- **Private names taken out of the public files:** the example gate decision was
  signed with the owner's real first name, `.gitignore` and `SKIP_DIRS` named a
  private workflow's leftovers, and a template pointed at one particular agent's
  instructions file. The `SKIP_DIRS` entry was redundant anyway — the walk
  already skips every name starting with a dot.
- `README.md`: said 6 tests in under 0.1s; there are 25 taking about 20s, because
  several build real git repositories. The exit-1 and exit-2 sections now list
  every finding and error this version prints, and a paragraph says what git is
  used for and that it is not required.
- `SKILL.md`: the checker is called by a path placeholder, because an agent runs
  from a project's folder and `scripts/check_houses.py` resolves to nothing
  there.
- `templates/`: `decisiones/` renamed to `decisions/` in two guides, so a reader
  following `SKILL.md` and a reader following a template build the same folder;
  `<nombre>` to `<name>`; and the status page's fifth heading matches its guide.
- `CREDITS.md`, `README.md`: Chadrien Solance and Gemini 4 Neon credited for the
  ideas named above.
- `README.md`: its flowchart and its limits table were still describing the
  version before this round — the chart named three kinds of finding where
  there are now five, and the table said nothing about git. Both now say what
  the program does, and the table states that git is used where it is there and
  not required where it is not.
- `tests/test_check_houses.py`: 19 tests to 25.
- `README.md`, `templates/PUBLIC_README.md`: both Mermaid diagrams rendered cut
  on GitHub. A line break inside a node was written as a backslash-n, which
  GitHub renders literally or clips the label at, and the long labels in a
  left-to-right flowchart pushed the drawing past the column width. Breaks are
  `<br/>` now, labels are under forty characters, and both charts run top-down.
  The rule is in `templates/HOW_TO_WRITE_THE_PUBLIC_README.md`, where it is read
  before a diagram gets drawn: **correct Mermaid syntax can still render cut, and
  nothing in the file says so - the rendered page has to be opened and looked at.**

files:
- `scripts/check_houses.py`
- `tests/test_check_houses.py`
- `SKILL.md`
- `README.md`
- `CREDITS.md`
- `CHANGELOG.md`
- `.gitignore`
- `templates/HOW_TO_WRITE_THE_CHANGELOG.md`
- `templates/HOW_TO_WRITE_THE_STATUS_PAGE.md`
- `templates/README.md`
- `templates/plan.md`
- `templates/artifact.html`

VERIFIED BY HAND (Windows, Python 3.12):
- 25 tests green.
- The subfolder, deleted-file and no-commits cases each give the opposite answer
  to before the fix.
- A tracked file named with a tilde is seen as a working-tree change.
- A fresh clone of this repository is still measured by commit times.
- With the prefix fix removed, the subfolder test goes red, then passes again
  once it is back.
- A grep for every private name in this house comes back with nothing outside
  `.git`.

OPEN:
- Run on Windows only. Linux is next for this machine; macOS nobody here owns,
  so the code is written to run there and nobody has seen it do so.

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
