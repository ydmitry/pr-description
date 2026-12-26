# pr-description

A Claude Code skill that writes or updates a pull request's title and description. The body has a short part that is enough on its own, a line, and a long part with the proof:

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

## Install

```bash
ln -s "$PWD/skills/pr-description" ~/.claude/skills/pr-description
```

Then ask for a PR, or for a better description of an open one. The skill does not commit, push or wait for CI. With `skimmable-writing`, `draw-figures` and `gh-attach-images` installed it uses them for a long text and for pictures; it works without them.

## What it changes

Without the skill, Sonnet 5.6 was already honest about tests. It left out the reason for the change, even when an issue or a commit message gave it. Numbers and limits: [evals/RESULTS.md](evals/RESULTS.md). The design: [docs/superpowers/specs](docs/superpowers/specs/2026-12-26-pr-description-design.md).
