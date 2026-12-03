# How the public README gets written

*For the front door of anything you publish. Not the house README: that one is
`README.md` beside this file, and it is for you. This one is for a stranger.*

---

## The order is the whole point

A stranger reads top to bottom and leaves whenever they stop caring. So each
section earns the next one:

| | Section | What the reader is asking |
|---|---|---|
| 1 | name + one line | *what is this?* |
| 2 | how it works | *what actually happens?* |
| 3 | the problem | *do I have this problem?* |
| 4 | install and run | *can I see it work right now?* |
| 5 | how to use it | *what does it look like for my case?* |
| 6 | limits and scope | *where does it stop?* |
| 7 | shape it to your own setup | *can I make it mine?* |
| 8 | credits and licence | *who made this, and what may I do with it?* |

🔴 **Limits come late, never near the top.** A reader who meets the edges of a
tool before being told its shape has nothing to attach them to.

🔑 **The self-test goes in the install section, before the examples.** A
stranger who proves it works on their own machine in a few seconds has already
decided to trust the rest of the page.

## Written for somebody who is NOT technical

Most READMEs are written to sound impressive to other engineers. A page that
explains itself to a person who only wants the thing to work is rarer than any
feature.

**Plain words.** Every technical word carries its explanation beside it, in the
same line. If a sentence needs the reader to already know what an audit hook is,
the sentence is for you, not for them.

**Emojis as signposts: one per heading.** They make the page scannable from the
top. A page with three per line reads like a toy and loses the reader who came
with a real problem.

**A drawing wherever there is a mechanism to understand.** GitHub paints Mermaid
diagrams by itself — plain text in the file, a real picture on the page, nothing
to host. Put one line underneath saying the same thing in words, for whoever
reads with pictures off.

🔴 **A line break inside a node is `<br/>`, never a backslash-n.** GitHub renders
the backslash form literally or clips the label at it, so the picture arrives cut
— and it looks right in the file, which is why it survives review.

```
A["Two lines<br/>in one node"]
```

🔴 **Keep every label under about forty characters, and prefer `flowchart TD`
over `LR` once there are more than three nodes.** A long label stretches the
whole diagram sideways, and GitHub clips what runs past the column width instead
of wrapping it. Break the text with `<br/>` and let the drawing grow downward,
where the page has room.

**Open the rendered page and look at the diagram** before calling it done. A
Mermaid block with correct syntax can still render cut, and nothing in the file
says so.

🔴 **Colour lives in the drawings, not in the text.** GitHub strips styling from
a README: **a word cannot be made red.** What can carry colour is a diagram, an
image, or a badge.

**Tables, wherever something is compared or listed.** A limit, an option, a
flag, a version: all of it reads in a table and drowns in a paragraph. ✅ and ❌
in a column say *does it / does it not* faster than any sentence, and somebody
who is not technical can read a table without reading the page.

**The command blocks stay bare.** Somebody who came to solve a problem is
scanning for the line they can copy. Friendly everywhere else; the commands
clean.

## The files that go beside it

For a small repo, these and nothing else:

- `README.md` — this page
- `LICENSE`
- `CREDITS.md` — pointed to from the README, never pasted into it
- the code
- **the tests, runnable in one command.** *This is what makes a stranger trust
  it, more than any paragraph*
- `CHANGELOG.md`, when the thing will keep moving

**What does NOT go in:** a contributing guide, a code of conduct, issue
templates, badges, a roadmap. **Those are for a project with a crowd.** A small
repo dressed like a large one is pretending, and the first honest reader
notices.

## Two sections almost nobody writes

**Limits and scope.** Every weakness you know, named plainly, *including the
ones you decided not to fix and why.* This is not a confession: a tool that
names its edges can be trusted inside them. Where a limit comes from the
mechanism itself, say what would be needed instead.

**Shape it to your own setup.** What you publish is a baseline, not a product.
Somebody else's setup is shaped differently, so the page says which parts are
meant to be changed — the lists, the thresholds, the folders — **with the file
and the place each one lives**, and one line on what a bigger setup would have
to change.

## Before it goes out

- **Nothing private is in it.** Names, paths, folder names from your own
  machine. Looked at, not assumed.
- **Every command in it was run**, on the machine named in the page.
- **Every number in it was measured**, and the page says it is one measurement,
  not a promise.
- **Nothing is promised with the word "always"** unless it is true with no
  exception.
- **No line that compares this to somebody else's tool.** Saying what yours does
  while glancing sideways at theirs is not describing, it is defending.
