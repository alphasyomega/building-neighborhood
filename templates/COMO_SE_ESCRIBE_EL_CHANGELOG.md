# How to write the CHANGELOG

**Who reads it:** an agent arriving at this project with no memory of it, or a
session resumed days later whose memory of the code is stale.

**What it has to do:** let that reader start work without reading the whole
project, and stop it from re-opening something already settled.

## Four kinds of line, and each earns its place

| Line | Written when | Why it saves |
|---|---|---|
| **what changed** + `files:` | every change | names where to look; nobody sweeps the folder |
| **CLOSED:** | a thing is settled | **this is the expensive one.** A reviewer that re-opens a closed question costs a whole round |
| **OPEN:** | something is broken or undecided | names who decides, so nobody guesses |
| **MOVED:** | a file or job changed place | the pointer, so a chain does not end nowhere |

## Rules

- **Newest on top.** A reader stops when it has enough.
- **Name files by path.** Not "the runner" -- `scripts/code_mode.py`.
- **One line per change.** The reasoning lives in `decisiones/`.
- **Write what happened, not what was intended.** "Added X" only if X is on disk.
- **CLOSED entries are permanent.** They are the standing version of "do not
  re-open this" -- written once here instead of retyped into every work order.

## Example

    ## 2026-11-21

    - **The witness now uses the exception trail instead of guessing.**
      files: `scripts/code_mode.py` `tests/test_witness.py`
    - **CLOSED: the os.walk silence** -- do not re-open.
    - **OPEN: where the resumed session id is stored** -- the owner decides.
