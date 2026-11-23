# How to write the project's page

**What it is for: orienting.** One screen where the whole project can be seen at
once — what it is, how the pieces fit, where it stands.

🔑 **It is not a prettier CHANGELOG. They answer different questions:**

| | Answers |
|---|---|
| 📓 **CHANGELOG** | *"what moved since I last looked?"* — a list in time order, for agents |
| 🗺️ **the page** | *"what IS this, and where is it?"* — the shape, all at once |

**You can read a hundred changelog lines and still not know what the project is.**
That is what the page is for.

**Who reads it:** the owner first — **it is the only one of the twelve that is for
them**, since the rest is markdown on a disk they cannot read from their phone. Then
the rest of the house, then whoever opens the repo when it goes public.

## The five sections, in order

| | Section | Answers |
|---|---|---|
| ① | **What it is** | in two lines, in house words. Plus one line that belongs to the owner |
| ② | **Why it exists** | what broke, what it cost, what nobody saw in time |
| ③ | **How it works** | the pieces, as a table or numbered steps |
| ④ | **The rules** | the ones that are not negotiable, each with its why |
| ⑤ | **Where it stands, with the date** | **the one the owner actually opens the page for** |

**Section 5 ends with one line: what is waiting on the owner's word.** When nothing is,
it says "nothing." *The owner should never have to guess whether they are holding
something up.*

## Rules

- **Honest over flattering.** `not written` and `blocked` are real states and
  they go on the page. A page that only shows green is useless to the owner.
- **House words, not jargon.** If a term has to be used, say what it means on
  the same line.
- **The owner's words get quoted as the owner's**, with the date. The page is also where a
  decision of the owner's stays visible.
- **The date goes in the "where it stands" heading.** A state with no date is a
  claim with no age.
- **Born with the project, even empty.** A page that says "design approved,
  nothing built" is honest. **A promised page that never arrives is the bug** --
  two projects in the map table still say "página pendiente."
- **Updated before closing.** Same rule as the CHANGELOG. **If the page says
  something the disk does not, the disk wins and the page gets fixed.**

## How to use the template

🔑 **It is a floor, not a cage.** Five sections, working colors and honest state
pills, so nobody ever skips the page because starting from blank felt like work.
**Throw a section out, add three, change the whole look — whatever the project
needs.** A project with a diagram should have a diagram; one that is about
numbers should show numbers.

*That is the actual bug it fixes: two projects in the map table still say
"página pendiente" because making a page felt like a project of its own.*

`artifact.html` is a complete working page. Change the six color tokens at the
top of `:root` so the project has its own face; **everything else can stay.**

Then fill the five sections. **Delete a section that has nothing true in it** --
an empty section is an empty room.

## Publishing it

    Artifact(file_path="<the file>", icon="<one plain word>",
             description="<one sentence>")

**`icon`** is one short generic word -- `blueprint`, `relay`, `monitor`. Never a
brand. **It never changes for the life of the page.**

**Republish the same file path to update it.** Keep its URL; it goes in
`INDEX.md`, in the project's README, and in the map table in
`~/.claude/CLAUDE.md`.
