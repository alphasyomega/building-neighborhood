# building-neighborhood — a house for every project, before any code

> **A project gets its house before it gets code.** Twelve things, in order, and the repo comes last.

A [Claude Code](https://claude.com/claude-code) skill. Drop it in `~/.claude/skills/` and it loads itself when a new project starts.

---

## 🏘️ What it is for

**A document you have to remember gets skipped at two in the morning. A skill loads.**

This one answers a question that keeps costing people days: *where does this thing live, and what does it need before I start writing it?* It makes a project's folder, its plan, its decisions, its CHANGELOG, its licence, its row in your index — **twelve things — and only then the code.**

| | |
|---|---|
| ✅ **Use it when** | a new project starts, large or small, before the first line of code |
| 🚫 **Not for** | writing the code itself, or watching what is already running |

## 🚪 It asks first whether this is a project at all

**Five questions before anything gets built**, because a house for a one-off costs as much as leaving a real project homeless. Three or more yes and it builds; mostly no and it tells you to just do the work.

## 💡 Why it works this way

**No empty rooms.** Every file a project is born with says something true, including "this is not decided yet, and here is who decides." *An empty file reads as handled — the same bug as a program that answers "nothing" when the truth is "I could not look."*

**The CHANGELOG is for agents, not for people.** It is how a returning session learns what changed while it was away. A stale one makes a resumed session trust its own stale memory, which is exactly the thing it exists to prevent.

**Build for where it is going to run.** If you know you will move machines one day — a different OS, a server, someone else's laptop — write for there now, and mark anything that only works where you are today as a bridge in the CHANGELOG. *A platform-specific piece does not fail loudly after a move. It silently stops existing: nothing runs, nothing errors, and whatever depended on it goes quiet.*

**The repo comes last.** A project that has a plan, decisions and a changelog before it has code is a project someone can pick up. One that got a repo first is a folder of guesses.

## 📏 Limits and scope

| | |
|---|---|
| 🧱 **It builds structure, not code** | every file is born saying something true, including "this is not decided yet, and here is who decides" |
| 📂 **You set your own folders** | the skill uses `<your-projects-folder>` and `INDEX.md` placeholders — edit them once to your layout |
| 🤖 **It is written for an agent to follow** | the CHANGELOG rules in particular are for a returning session, not for a person |
| 🐧 **It assumes you might move machines** | it asks you to name Windows-only parts as bridges so a migration finds them |

## ⚠️ Warnings

> 🔴 **EDIT THE PLACEHOLDERS BEFORE YOU USE IT.**
> `<your-projects-folder>`, `<your-notes-folder>`, `<your-loose-folder>` and `INDEX.md` are yours to set. Until you do, the skill points nowhere.

📄 **It will tell you to write a licence file that says `NOT LICENSED YET`.** That is on purpose — an unlicensed repo is one nobody may legally use. **Pick yours before you publish.**

🏠 **Some of this is opinion, not law.** Twelve files is a lot for a small thing. Take what is useful and drop the rest.

## 📦 What is in here

| | |
|---|---|
| `SKILL.md` | the skill |
| `templates/` | the starting text for each of the twelve, plus three documents on how to write them: a CHANGELOG for agents, a status page for a human, and the public README for a stranger |
| `scripts/check_houses.py` | optional zero-dependency Python checker (0 AI tokens) that verifies every project house has `README.md`, `CHANGELOG.md`, `LICENSE`, and an `INDEX.md` row |
| `tests/test_check_houses.py` | unit tests for `check_houses.py` (`python -m unittest discover -s tests`) |

## 📄 Licence

**MIT.** Copy it, change it, fold it into your own workflow. It is a checklist, not a cathedral.

## 🙏 Credit

See `CREDITS.md`.

---

*With love, for Love.*
