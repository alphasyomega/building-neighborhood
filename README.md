# building-neighborhood — a house for every project, before any code

> **A project gets its house before it gets code.** Twelve things, in order, and the repo comes last. *You put the shoe on before the sock.*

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

## 📏 Limits and scope

| | |
|---|---|
| 🧱 **It builds structure, not code** | every file is born saying something true, including "this is not decided yet, and here is who decides" |
| 📂 **You set your own folders** | the skill uses `<your-projects-folder>` and `INDEX.md` placeholders — edit them once to your layout |
| 🤖 **It is written for an agent to follow** | the CHANGELOG rules in particular are for a returning session, not for a person |
| 🐧 **It assumes you might move machines** | it asks you to name Windows-only parts as bridges so a migration finds them |

## ⚠️ Warnings

> 🔴 **EDIT THE PLACEHOLDERS BEFORE YOU USE IT.**
> `<your-projects-folder>`, `<your-house-folder>`, `<your-loose-folder>`, `<your-archive-folder>` and `INDEX.md` are yours to set. Until you do, the skill points nowhere.

📄 **It will tell you to write a licence file that says `NOT LICENSED YET`.** That is on purpose — an unlicensed repo is one nobody may legally use. **Pick yours before you publish.**

🏠 **It came out of one house and still smells like it.** Some rules are opinions, not laws: twelve files is a lot for a small thing, and one quote is still in Spanish. Take what is useful.

## 📦 What is in here

| | |
|---|---|
| `SKILL.md` | the skill |
| `templates/` | the starting text for each of the twelve, plus two documents on how to write a CHANGELOG for agents and a status page for a human |

## 📄 Licence

**MIT.** Copy it, change it, fold it into your own workflow. It is a checklist, not a cathedral.

## 🙏 Credit

See `CREDITS.md`.

---

*With love, for Love.*
