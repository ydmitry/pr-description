# pr-description

A Claude Code skill that writes or updates a pull request's title and description. How much it writes depends on the change.

| The change | The description |
|---|---|
| **A small fix,** or a few lines of documentation or settings | two to four short plain paragraphs (what went wrong, what happens now, what was checked) and one figure |
| **Anything larger** | the problem as a plain story, one figure, an example, then what changed, results, testing, live testing and known limits under ordinary headings |
| **A repo with a PR template** | the template's own headings, with the text above any checklist |

The skill file holds [a whole example](skills/pr-description/SKILL.md#anything-larger).

## The figure

Every description gets one overview figure: before and now, side by side, showing the same thing twice. It stands after the opening story, or among the paragraphs of a small fix. Measured results go into a table as well. [references/overview-figure.md](skills/pr-description/references/overview-figure.md) says what to draw.

![Before, a killed git's lock made the resume fail. Now the resume waits until nothing is at work, removes the lock and goes on.](skills/pr-description/references/before-now-time.png)

It needs `draw-figures` and a way to attach a picture. Without them the description has no figure, and the reply says so.

## Install

```bash
ln -s "$PWD/skills/pr-description" ~/.claude/skills/pr-description
```

Then ask for a PR, or for a better description of an open one. The skill does not commit, push or wait for CI. With `skimmable-writing`, `draw-figures` and `gh-attach-images` installed it uses them for a long text and for pictures; it works without them.

## What it changes

Without the skill, Sonnet 5.6 was already honest about tests. It left out the reason for the change, even when an issue or a commit message gave it.

**The numbers in [evals/RESULTS.md](evals/RESULTS.md) belong to the first version, of 26 December 2026.** The skill has been rewritten since: the plain story, the figure and the part for live testing came later, and the numbers have not been updated for the present text. The [first design](docs/superpowers/specs/2026-12-26-pr-description-design.md) is kept for its reasons and is out of date in the same way.

## Licence

[MIT](LICENSE). [NOTICE](NOTICE) names the skills that some of its ideas come from.
