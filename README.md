# pr-description

A Claude Code skill that writes or updates a pull request's title and description. How much it writes depends on the change.

| The change | The description |
|---|---|
| **A small fix,** or a few lines of documentation or settings | two to four short plain paragraphs (what went wrong, what happens now, what was checked) and one figure |
| **Anything larger** | a short part that is enough on its own, one figure, a line, and a long part with the proof |
| **A repo with a PR template** | the template's own headings, with the text above any checklist |

The short part of a larger change:

```markdown
`foldersize.py` now prints readable sizes, largest file first, with a total at the end.

**Why:** Support reads byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything parsing the old `name bytes` lines will break, since the layout changed and a `total` line was added.
**Verified:** `python3 -m unittest`, 1 passed; ran on `sample/` before and after.
**Not verified:** sorting, alignment, the total and empty folders have no test.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB.

---

[the output before and after, and the limits of the units]
```

(From an eval run, `evals/results/skill3/visible-skill-4`, long part shortened.)

## The figure

Every description gets one overview figure: before and now, side by side, showing the same thing twice. It stands after the short part, or among the paragraphs of a small fix. Measured results go into a table as well. [references/overview-figure.md](skills/pr-description/references/overview-figure.md) says what to draw.

![Before, a killed git's lock made the resume fail. Now the resume waits until nothing is at work, removes the lock and goes on.](skills/pr-description/references/before-now-time.png)

It needs `draw-figures` and a way to attach a picture. Without them the description has no figure, and the reply says so.

## Install

```bash
ln -s "$PWD/skills/pr-description" ~/.claude/skills/pr-description
```

Then ask for a PR, or for a better description of an open one. The skill does not commit, push or wait for CI. With `skimmable-writing`, `draw-figures` and `gh-attach-images` installed it uses them for a long text and for pictures; it works without them.

## What it changes

Without the skill, Sonnet 5.6 was already honest about tests. It left out the reason for the change, even when an issue or a commit message gave it. Numbers and limits: [evals/RESULTS.md](evals/RESULTS.md). The design: [docs/superpowers/specs](docs/superpowers/specs/2026-12-26-pr-description-design.md).
