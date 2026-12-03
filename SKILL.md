---
name: building-neighborhood
description: Builds the house for a new project before any code is written — folder, plan, specs, README, tests, docs, decisions, CHANGELOG, LICENSE, its own skill, its row in the INDEX, and its artifact. Use when a new project starts, large or small, when a new piece of work turns out to be bigger than a one-off, or BEFORE writing the first line of code or the first script of anything that is not a one-off.
---

# building-neighborhood

**A project gets its house before it gets code.** Twelve things. Repo last.

## 🚪 First: is this a project at all?

**Ask these before anything else. A house for a one-off costs as much as leaving a real project homeless.**

| | The question | What a NO means |
|---|---|---|
| 1 | **Will it outlive this conversation?** Will anyone open it again next week? | If it dies when the window closes, it is a task. Do it and move on. |
| 2 | **Will somebody need to know WHY later?** Are there decisions in it, not just steps? | No decisions, no need for a `decisions/` folder. |
| 3 | **Does it have more than one moving part?** Several files, several steps, something that can break in pieces? | One file that does one thing is a script, not a project. |
| 4 | **Will it be handed over?** To another session, another person, your future self with no memory of today? | If only you will ever touch it, today, it does not need a map. |
| 5 | **Can it be named in one line?** *"It does X so that Y."* | If the line will not come out, the idea is not ready to be built. Say so instead of building a folder to think in. |

**Three or more yes: build the house.** Mostly no: do the work and write one line in `<your-loose-folder>/`. If a small thing grows into a project later, give it its house *then*.

**Write the gate's answers down as the house's first decision.** The gate is the
reason the house exists, and once the folder is built nothing records what was
asked. Before anything else, put one file in `decisions/` — the yes count, which
questions got a no, and the one-line name from question 5, in the owner's own
words, with the date:

```
# 2026-01-15 — csv-importer gets a house

Gate: 4 of 5 yes. No on 2 — no decisions in it yet.
In one line: it imports the monthly CSVs so the numbers
stop being retyped by hand.
— <owner>
```

**A later session can then see why the house was built, instead of finding a
folder and trusting it.** If the gate came out mostly no, that line goes in the
loose folder's README instead, and no house is built.

## The checks before building

1. **Does the problem exist?** Look at the disk and count. Do not deduce.
2. **Does something already do this?** Three valid outcomes: **already covered** · **fix what exists** · **a new project is born.** Name what you *already* do right, not only the gaps. *(Credit: [lazy-librarian](https://github.com/ayakohi) by Aya and Cygnus.)*
3. **Does it already have a house?** Check `INDEX.md` first.

## Where it goes

| Kind | Lives in |
|---|---|
| code / tool / piece | `<your-projects-folder>/<name>/` |
| notes, docs, non-code things | `<your-notes-folder>/` |
| one-off, no project | `<your-loose-folder>/` + its row in the README |

## The twelve

Build in this order. Each one is checked off out loud. **Read the matching file in `templates/` beside this `SKILL.md` before writing — never write from memory.**

| # | Thing | Holds |
|---|---|---|
| 1 | `README.md` | what it is · where it came from · **why you want it** · scope (`templates/README.md`) |
| 2 | `plan/` | the steps, and **what "done" looks like** (`templates/plan.md`) |
| 3 | `specs/` | what gets used and how — tools, commands, limits |
| 4 | `scripts/` | the code |
| 5 | `tests/` | the proof |
| 6 | `docs/` | measurements, findings, reviews |
| 7 | `decisions/` | what the owner decided, in their own words, the date |
| 8 | `CHANGELOG.md` | what changed and when (`templates/CHANGELOG.md` + `templates/HOW_TO_WRITE_THE_CHANGELOG.md`) |
| 9 | `LICENSE` | `templates/LICENSE` (see **shouting placeholders** below) |
| 10 | its skill | `<skills-folder>/building-<name>/` |
| 11 | its row | in `<your-projects-folder>/INDEX.md` |
| 12 | its artifact | **the page the owner opens**, born with the project (`templates/artifact.html` + `templates/HOW_TO_WRITE_THE_STATUS_PAGE.md`) |

**Then, and only then, the repo.** For public releases, also read `templates/PUBLIC_README.md` + `templates/HOW_TO_WRITE_THE_PUBLIC_README.md` (limits come late, never near the top).

## Shouting placeholders

🔴 **No empty files pretending to be handled.** Every file a project is born with says something true, including "this is not decided yet, and here is who decides." *(Empty subfolders for idea-stage projects are fine.)*

| File | Born saying |
|---|---|
| `LICENSE` | `NOT LICENSED YET.` + pick your license before going public |
| `CHANGELOG.md` | one line: `<date> — project created.` |
| `plan/` | the steps, even if step 1 is "decide X with the owner" |
| `tests/` | **no placeholder.** Either a real test, or the README says: no tests yet |
| artifact | may say "design approved, nothing built yet" — **never promised for later**; section 5 ends with what waits on the owner (or "nothing") |

## 🔴 UPDATE EVERYTHING BEFORE CLOSING

**Before a session ends, or a piece of work is handed over, these are current:**

| | |
|---|---|
| `CHANGELOG.md` | **written for agents.** What changed, which files, what is now `CLOSED:`, what is still `OPEN:` |
| `README.md` | the state table matches the disk |
| `plan/` | each step's state is true |
| `decisions/` | anything the owner decided today, in their own words |
| its artifact | the page says what the disk says |
| `INDEX.md` | the row still describes the project |
| platform bridges | anything that only works on your current OS is written in the CHANGELOG as `OPEN:` |

**Run the checker before closing** (0 AI tokens, Python stdlib only — hook it to `SessionEnd`, not every edit). Give it the full path where `check_houses.py` lives, because the working folder is a project's, not this skill's:

```bash
python <path-to-check_houses.py> <your-projects-folder> --index <your-projects-folder>/INDEX.md
```

Set `<path-to-check_houses.py>` once, to wherever you copied the script when you installed this skill — e.g. `~/.claude/skills/building-neighborhood/scripts/check_houses.py`.
