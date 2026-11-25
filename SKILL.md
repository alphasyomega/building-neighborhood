---
name: building-neighborhood
description: Builds the house for a new project before any code is written — folder, plan, specs, README, tests, docs, decisions, CHANGELOG, LICENSE, its own skill, its row in the INDEX, and its artifact. Use when a new project starts, large or small, when a new piece of work turns out to be bigger than a one-off, or BEFORE writing the first line of code or the first script of anything that is not a one-off.
---

# building-neighborhood

**A project gets its house before it gets code.** Twelve things. Repo last.

## The templates live beside this file

Every path below is relative to this skill's own folder:

```
~/.claude/skills/building-neighborhood/
├─ SKILL.md          <- this file
└─ templates/
   ├─ README.md
   ├─ PUBLIC_README.md
   ├─ plan.md
   ├─ LICENSE
   ├─ CHANGELOG.md
   ├─ artifact.html
   ├─ HOW_TO_WRITE_THE_CHANGELOG.md
   ├─ HOW_TO_WRITE_THE_PUBLIC_README.md
   └─ HOW_TO_WRITE_THE_STATUS_PAGE.md
```

🔴 **Read a template before writing the file it starts.** Do not write
any of the twelve from memory — open the template, copy it, then fill it in.

```bash
cat ~/.claude/skills/building-neighborhood/templates/README.md
```

## When this runs

Anything that is not a one-off gets a house. A script that will be run again,
a tool, a workflow, a piece. **If in doubt, it gets a house** — an empty house
costs minutes, a lost project costs a day.

## Where it goes

| Kind | Lives in |
|---|---|
| code / tool / piece | `<your-projects-folder>/<name>/` |
| notes, docs, non-code things | `<your-notes-folder>/` |
| one-off, no project | `<your-loose-folder>/` + its row in the README |

## The twelve

Build in this order. Each one is checked off out loud.

| # | Thing | Holds |
|---|---|---|
| 1 | `README.md` | what it is · where it came from · **why you want it** · scope. **Open `templates/README.md`** |
| 2 | `plan/` | the steps, and **what "done" looks like**. **Open `templates/plan.md`** |
| 3 | `specs/` | what gets used and how — tools, commands, limits |
| 4 | `scripts/` | the code |
| 5 | `tests/` | the proof |
| 6 | `docs/` | measurements, findings, reviews |
| 7 | `decisions/` | what the owner decided, in their own words, the date |
| 8 | `CHANGELOG.md` | what changed and when. **Open `templates/CHANGELOG.md` and read `templates/HOW_TO_WRITE_THE_CHANGELOG.md` first** |
| 9 | `LICENSE` | **Open `templates/LICENSE`**, and see **shouting placeholders** below |
| 10 | its skill | `~/.claude/skills/building-<name>/` |
| 11 | its row | in `<your-projects-folder>/INDEX.md` |
| 12 | its artifact | **the page the owner opens** — born with the project. Template: `templates/artifact.html`, rules in `templates/HOW_TO_WRITE_THE_STATUS_PAGE.md` |

**Then, and only then, the repo.**

## Shouting placeholders

🔴 **No empty rooms.** Every file a project is born with says something true,
including "this is not decided yet, and here is who decides."

| File | Born saying |
|---|---|
| `LICENSE` | `NOT LICENSED YET.` + **you pick your own license before it goes public** + without one, nobody may legally use it |
| `CHANGELOG.md` | one line: `<date> — project created.` |
| `plan/` | the steps, even if step 1 is "decide X with the owner" |
| `tests/` | **no placeholder.** Either a real test, or the README says in plain words: no tests yet |
| artifact | may say "design approved, nothing built yet" — **it may not be promised for later** |

## 🚪 First: is this a project at all?

**Ask these before anything else. A house for a one-off costs as much as
leaving a real project homeless.**

| | The question | What a NO means |
|---|---|---|
| 1 | **Will it outlive this conversation?** Will anyone open it again next week? | If it dies when the window closes, it is a task. Do it and move on. |
| 2 | **Will somebody need to know WHY later?** Are there decisions in it, not just steps? | No decisions, no need for a `decisions/` folder. |
| 3 | **Does it have more than one moving part?** Several files, several steps, something that can break in pieces? | One file that does one thing is a script, not a project. |
| 4 | **Will it be handed over?** To another session, another person, your future self with no memory of today? | If only you will ever touch it, today, it does not need a map. |
| 5 | **Can it be named in one line?** *"It does X so that Y."* | If the line will not come out, the idea is not ready to be built. Say so instead of building a folder to think in. |

**Three or more yes: build the house.** It will be opened again, and the next
person to open it is a stranger — even when that stranger is you.

**Mostly no: do the work, and write one line where you keep loose things.**

⭐ **And the honest middle: if it turns out later to be a project, give it its
house THEN.** A thing that grows into a project is normal. **A thing given a
house it never needed is twelve empty files nobody maintains, and an index row
that lies.**

## The checks before building

1. **Does the problem exist?** Look at the disk and count. Do not deduce.
   *If it does not exist, there is nothing to solve.*
2. **Does something already do this?** Three valid outcomes, and all three are
   good: **already covered** · **fix what exists** · **a new project is born.**
   *An audit that always concludes "we must build" is not an audit.*
   ⭐ **Name what you ALREADY do right, not only the gaps** — it is the same
   useful information, and it is what keeps this check honest.
   *([lazy-librarian](https://github.com/ayakohi) by Aya and Cygnus is one way to run
   this step. Any method works; the question is what matters.)*
3. **Does it already have a house?** Check `INDEX.md` first.

## 🔴 UPDATE EVERYTHING BEFORE CLOSING

**This is what keeps the other eleven from going stale.**

**Before a session ends, or a piece of work is handed over, these are current:**

| | |
|---|---|
| `CHANGELOG.md` | **written for agents.** What changed, which files, what is now CLOSED, what is still OPEN |
| `README.md` | the state table matches the disk |
| `plan/` | each step's state is true |
| `decisions/` | anything the owner decided today, in their own words |
| its artifact | the page says what the disk says |
| `INDEX.md` | the row still describes the project |
| platform bridges | anything that only works on your current OS is written in the CHANGELOG as `OPEN:`, so a future move finds it |

**The CHANGELOG is for agents, not for people.** Its shape and its rules are in
`templates/HOW_TO_WRITE_THE_CHANGELOG.md`.

## Templates

`templates/` holds the starting text of each file. They are starting points,
not forms to fill blindly — a README that says nothing true is worse than none.

| File | What it gives |
|---|---|
| `README.md` · `plan.md` · `LICENSE` | the starting text of the HOUSE readme — the one for you |
| `PUBLIC_README.md` + `HOW_TO_WRITE_THE_PUBLIC_README.md` | **the front door of anything you publish**, and a different page from the house one. Eight sections in a fixed order, because a stranger reads top to bottom and leaves when they stop caring: what it is · how it works · the problem · install and run · how to use it · limits · shape it to your own setup · credits and licence. 🔴 **Limits come late, never near the top** |
| `CHANGELOG.md` + `HOW_TO_WRITE_THE_CHANGELOG.md` | **written for agents.** Four kinds of line: changed + files · CLOSED · OPEN · MOVED |
| `artifact.html` + `HOW_TO_WRITE_THE_STATUS_PAGE.md` | **the page, and it is the only one of the twelve that is for the owner.** A working page: change six color tokens, fill five sections |

🔑 **The page exists so the owner can see where a project stands without asking anyone.**
Its section 5 ends with one line saying what waits on the owner's word — or "nothing",
so the owner never has to guess whether they are holding something up.
