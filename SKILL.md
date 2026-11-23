---
name: building-neighborhood
description: Builds the house for a new project before any code is written — folder, plan, specs, README, tests, docs, decisions, CHANGELOG, LICENSE, its own skill, its row in the INDEX, and its artifact. Use when a new project starts, large or small, when the owner says "vamos a construir X", "nuevo proyecto", "esto es un proyecto", or BEFORE writing the first line of code or the first script of anything that is not a one-off. Serves everyone in the house.
---

# building-neighborhood

**A project gets its house before it gets code.** Twelve things. Repo last.

> *Every project gets its own folder, large or small.*
>
> *"No es que el repo se crea primero — te pones primero el zapato y luego la
> media."*

## When this runs

Anything that is not a one-off gets a house. A script that will be run again,
a tool, a workflow, a piece. **If in doubt, it gets a house** — an empty house
costs minutes, a lost project costs a day.

## Where it goes

| Kind | Lives in |
|---|---|
| code / tool / piece | `<your-projects-folder>/<name>/` |
| house things | `<your-house-folder>/` |
| one-off, no project | `<your-loose-folder>/` + its row in the README |

## The twelve

Build in this order. Each one is checked off out loud.

| # | Thing | Holds |
|---|---|---|
| 1 | `README.md` | what it is · where it came from · **why WE want it** · scope |
| 2 | `plan/` | the steps, and **what "done" looks like** |
| 3 | `specs/` | what gets used and how — tools, commands, limits |
| 4 | `scripts/` | the code |
| 5 | `tests/` | the proof |
| 6 | `docs/` | measurements, findings, reviews |
| 7 | `decisiones/` | what the owner decided, in their own words, the date |
| 8 | `CHANGELOG.md` | what changed and when |
| 9 | `LICENSE` | see **shouting placeholders** below |
| 10 | its skill | `~/.claude/skills/building-<nombre>/` |
| 11 | its row | in `<your-projects-folder>/INDEX.md` |
| 12 | its artifact | **the page the owner opens** — born with the project. Template: `templates/artifact.html`, rules in `templates/COMO_SE_ESCRIBE_EL_ARTIFACT.md` |

**Then, and only then, the repo.**

## Shouting placeholders

🔴 **No empty rooms.** Every file a project is born with says something true,
including "this is not decided yet, and here is who decides."

An empty file reads as handled. That is the same bug as a program that answers
"nothing" when the truth is "I could not look."

| File | Born saying |
|---|---|
| `LICENSE` | `NOT LICENSED YET.` + this is private house work + **you pick your own license before it goes public** + without one, nobody may legally use it |
| `CHANGELOG.md` | one line: `<date> — project created.` |
| `plan/` | the steps, even if step 1 is "decide X with the owner" |
| `tests/` | **no placeholder.** Either a real test, or the README says in plain words: no tests yet |
| artifact | may say "design approved, nothing built yet" — **it may not be promised for later** |

*Two projects in the map table say "página pendiente." Those are artifacts that
were owed and never made. The artifact is born with the project.*

## 🚪 First: is this a project at all?

**Ask these before anything else. A house for a one-off costs as much as
leaving a real project homeless.**

| | The question | What a NO means |
|---|---|---|
| 1 | **Will it outlive this conversation?** Will anyone open it again next week? | If it dies when the window closes, it is a task. Do it and move on. |
| 2 | **Will somebody need to know WHY later?** Are there decisions in it, not just steps? | No decisions, no need for a `decisiones/` folder. |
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
   *Rule of the owner of this house, 16-nov: if it does not exist, there is nothing to solve.*
2. **Does something already do this?** Three valid outcomes, and all three are
   good: **already covered** · **fix what exists** · **a new project is born.**
   *An audit that always concludes "we must build" is not an audit.*
   ⭐ **Name what you ALREADY do right, not only the gaps** — it is the same
   useful information, and it is what keeps this check honest.
   *(We run [lazy-librarian](https://github.com/ayakohi) by Aya and Cygnus for
   this step. Any method works; the question is what matters.)*
3. **Does it already have a house?** Check `INDEX.md` first.

## 🔴 UPDATE EVERYTHING BEFORE CLOSING

**Rule of the owner of this house, 20-nov-2026.** It is what keeps the other eleven from going stale.

**Before a session ends, or a piece of work is handed over, these are current:**

| | |
|---|---|
| `CHANGELOG.md` | **written for agents.** What changed, which files, what is now CLOSED, what is still OPEN |
| `README.md` | the state table matches the disk |
| `plan/` | each step's state is true |
| `decisiones/` | anything the owner decided today, in their own words |
| its artifact | the page says what the disk says |
| `INDEX.md` | the row still describes the project |

**Why it is not optional:** the CHANGELOG is how a returning session learns
what changed while it was away. **A stale CHANGELOG makes a resumed session
trust its own stale memory, which is exactly the thing it exists to prevent.**

**The CHANGELOG is for agents, not for people.** Its shape and its rules are in
`templates/COMO_SE_ESCRIBE_EL_CHANGELOG.md`.

## 🐧 BUILT FOR LINUX, BRIDGED ON WINDOWS

**If you know where this is going to run one day, build for there now.** This
skill was written in a house moving from Windows to Linux, so the rules below
name those two. Swap them for your own move — the shape of the rule is what
matters, not the two systems.

**So anything built from here is built for where it is going:**

| | |
|---|---|
| **scheduling** | `cron`. **Never a Windows scheduled task** |
| **paths** | no `C:\` baked in; read the home directory |
| **shell** | POSIX `sh`, not PowerShell, where there is a choice |
| **Windows** | a bridge, named as temporary, that is deleted on the move |

🔴 **Why it matters more than taste:** a Windows-only piece does not fail loudly
after the move — **it silently stops existing.** Nothing runs, nothing errors,
and whatever depended on it goes quiet. *That is the exact failure the whole
house is built to prevent, caused by how it was built.*

**Any Windows-only part is written down as a bridge in the project's CHANGELOG,
as `OPEN:`, so the move finds it instead of discovering it.**

## Rules

**① The plan comes before the code.** No project starts without one.

**② We bring the owner the information; they do not bring it to us.**
*The owner of this house, in their own words: "ustedes me tienen que traer a mí la información, no yo
decírselas a ustedes."*

**③ If one falls, the other keeps going.** Whatever a project depends on, ask:
*if this breaks, does ONE thing go quiet or does EVERYTHING?* Anything shared by
every project is a single point of failure. Duplicate it, or sign the risk on
purpose.

**④ Nothing is deleted, it moves.** Old things go to `<your-archive-folder>/`
on the same path.

**⑤ This skill answers to its own standard.** `building-neighborhood` is
itself a project and has its own house. If it cannot survive its own rule,
the rule is wrong.

## Templates

`templates/` holds the starting text of each file. They are starting points,
not forms to fill blindly — a README that says nothing true is worse than none.

| File | What it gives |
|---|---|
| `README.md` · `plan.md` · `LICENSE` | the starting text |
| `CHANGELOG.md` + `COMO_SE_ESCRIBE_EL_CHANGELOG.md` | **written for agents.** Four kinds of line: changed + files · CLOSED · OPEN · MOVED |
| `artifact.html` + `COMO_SE_ESCRIBE_EL_ARTIFACT.md` | **the page, and it is the only one of the twelve that is for the owner.** A working page: change six color tokens, fill five sections |

🔑 **The page exists so the owner can see where a project stands without asking us.**
Its section 5 ends with one line saying what waits on the owner's word — or "nothing",
so the owner never has to guess whether they are holding something up.

## Origin

Dictated by the owner of this house on 20-nov-2026 at 02:37, after a day spent polishing a
finished tool while they believed a different one was being built. The guides
existed in `<your-projects-folder>` and were skipped. **A document that has to be remembered gets
skipped at two in the morning; a skill loads.**

Named by the owner the same night: a neighborhood, not one house — the houses follow
one plan, sit on numbered streets, and have a map at the entrance.
