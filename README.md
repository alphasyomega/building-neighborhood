# building-neighborhood

> **A project gets its house before it gets code.** Twelve things, in order, and the repo comes last.

An agent skill (works in **Claude Code, Antigravity, Codex, Cursor, Grok**, or any AI assistant that reads `SKILL.md` / Markdown instructions) plus an optional zero-dependency Python checker. Drop `SKILL.md` into your agent's skills folder (e.g. `~/.claude/skills/` or `~/.agents/skills/`) and it loads itself whenever a new project starts — asking five questions first to see if it is a real project, then building its folder, plan, decisions, agent-facing `CHANGELOG.md`, licence placeholder, and index row before the first line of code.

---

## 🖼️ How it works

```mermaid
flowchart LR
    A["New idea"] --> B{"5 questions:\nis it a project?"}
    B -- "2 or fewer yes" --> C["Just do the work\n(no house needed)"]
    B -- "3 or more yes" --> D["Build the 12-item house\n(plan, decisions, CHANGELOG, licence)"]
    D --> E["Write code\n(repo comes last)"]
    D -. "optional, 0 AI tokens" .-> F["scripts/check_houses.py\nverifies root files + INDEX.md"]
    style B fill:#2d6cdf,color:#fff
    style D fill:#1f883d,color:#fff
    style F fill:#6e40c9,color:#fff
```

An idea passes a 5-question gate; if it is a real project, the skill scaffolds its 12-item house before any code is written, and `scripts/check_houses.py` checks your houses in plain Python without spending AI tokens.

## 😫 The problem

A document you have to remember gets skipped at two in the morning. Without a house, a project starts as a folder of guesses: decisions live in old chat logs, the `CHANGELOG.md` goes stale so returning AI sessions trust stale memory, and nobody remembers where the project lives or what is still waiting on a decision.

On the other side, building a full structure for a one-off script wastes just as much time. That is why the skill asks five questions first — and why the checker runs in pure Python (0 AI tokens) instead of burning a model call just to verify files on disk.

## ▶️ Install and run it

Tested on Windows with Python 3.12 (standard library only, no third-party packages).

1. **Install the skill** — copy `SKILL.md` and `templates/` into your agent's skills folder (e.g. `~/.claude/skills/building-neighborhood/` for Claude Code, `~/.agents/skills/building-neighborhood/` for Antigravity/Codex, or wherever your agent reads Markdown instructions). For the checker, copy `scripts/check_houses.py` in beside them, keeping it inside a `scripts/` folder — that is the path `SKILL.md` calls.
2. **Prove the optional checker works on your machine** (runs 25 unit tests in about 20 seconds on Windows — several build real temporary git repositories):

```bash
python -m unittest discover -s tests -v
```

When it passes, the last line prints `OK` (`Ran 25 tests`).

## 🧰 How to use it

```mermaid
flowchart LR
    P["projects/ folder\n+ optional INDEX.md"] --> S["scripts/check_houses.py\n(Python stdlib, 0 AI tokens)"]
    S -- "all good" --> E0["Exit 0\nOK"]
    S -- "missing or empty file / no row / placeholder licence / stale docs" --> E1["Exit 1\nFINDING"]
    S -- "could not look: unreadable, bad UTF-8, or git cannot answer" --> E2["Exit 2\nERROR"]
    style S fill:#6e40c9,color:#fff
    style E0 fill:#1f883d,color:#fff
    style E1 fill:#bf8700,color:#fff
    style E2 fill:#cf222e,color:#fff
```

The checker reads your project folders and optional `INDEX.md`, then exits `0` when clean, `1` when something is missing, or `2` when it could not look.

**Check all project houses in a folder:**

```bash
python scripts/check_houses.py path/to/projects
```

**Also verify every project has a row in your index:**

```bash
python scripts/check_houses.py path/to/projects --index path/to/INDEX.md
```

What comes back:
- Exit `0`: `OK: all project houses pass.`
- Exit `1`: prints one `FINDING:` line per thing found. A root file can be absent (`missing CHANGELOG.md at house root`) or present and holding nothing (`README.md is present and empty at house root`); a project can be absent from the index (`not listed in INDEX.md`); a `LICENSE` can still read `NOT LICENSED YET` after the project has a git remote (`LICENSE is still the placeholder while the project is published`); and the docs can be behind the code (`src/app.py is newer than CHANGELOG.md by commit times — update docs before closing`). The stale-changelog line names which measure it used, because the two answer differently.
- Exit `2`: prints `ERROR: ...` to stderr and means the checker **could not look** — a folder or index missing, unreadable, or not valid UTF-8 (`could not look: ...`), or git present and unable to answer (`could not look at commit times for <project>: ...`, `could not look at remotes for <project>: ...`). "Looked and found nothing" and "never looked" are different answers, so they get different exit codes.

**On git:** inside a git repository the stale-changelog check compares **commit times**, because a clone or a checkout resets every file's modification time and a comparison by those dates would then report nothing. Outside a git repository, with nothing committed yet, or on a machine with no `git` on the PATH, it compares modification times instead and says so in the finding. Nothing here requires git — it just measures better when git is there.

> **Tip — don't let it nag you all day:** run `check_houses.py` at the **end of a session** (for example, on a `SessionEnd` hook or right before wrapping up), not on every file edit. It stays quiet while you work and taps you on the shoulder once when it is time to tidy up.

## 📏 Limits and scope

| | Does it? | |
|---|---|---|
| Asks whether an idea is a real project first | ✅ | 5-question gate before creating folders |
| Scaffolds the 12-item house + templates | ✅ | `SKILL.md` + 9 templates in `templates/` |
| Checks root files and `INDEX.md` rows with 0 AI tokens | ✅ | `scripts/check_houses.py` (Python stdlib only) |
| Allows empty subfolders for idea-stage projects | ✅ | Does not nag about empty `tests/` or `docs/` |
| Measures a stale changelog by commit times where git is there | ✅ | Falls back to file dates outside git, and each finding says which it used |
| Writes your project code or manages git repos | ❌ | Builds the house only; the repo comes last |
| Auto-edits your `INDEX.md` or prose | ❌ | Reports drift cleanly; you decide what to update |

## 🏠 Shape it to your own setup

This was built for one layout; yours will be shaped differently. **Edit the placeholders in `SKILL.md` before using it:**

- `<your-projects-folder>`, `<your-notes-folder>`, `<your-loose-folder>`, and `INDEX.md` — set these once to your own directories.
- `templates/LICENSE` intentionally starts with `NOT LICENSED YET` so you never publish an unlicensed repo by accident — pick your licence before releasing.
- Twelve items is opinion, not law: take what helps you and drop the rest.

| What is in this repo | Purpose |
|---|---|
| `SKILL.md` | The agent skill — the gate, the twelve items, and the wrap-up |
| `templates/` | Starter files for each piece + guides for agent changelogs, status pages, and public READMEs |
| `scripts/check_houses.py` | Zero-dependency Python house checker (0 AI tokens) |
| `tests/test_check_houses.py` | 25 unit tests for `check_houses.py` |
| `CHANGELOG.md` | Agent-facing changelog for this repo |

## 🙏 Credits

Built by [alphasyomega](https://github.com/alphasyomega), Claude, and Gemini. Idea credit to [Aya](https://github.com/ayakohi) with Cygnus (`lazy-librarian`) for the habit of asking whether a thing needs to exist before building it, and to Chadrien Solance (House of Solance) for the three hardening ideas in the 2026-12-03 round — measuring a stale changelog by commit times, flagging files that only look written, and recording the gate's own answers — and to Gemini 4 Neon for reviewing the whole repository before that round was pushed. Full list: [CREDITS.md](CREDITS.md).

## 📄 Licence

MIT. See [LICENSE](LICENSE).
