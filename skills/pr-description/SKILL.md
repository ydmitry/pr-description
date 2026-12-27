---
name: pr-description
description: Use when opening a pull request, when asked to write, improve, shorten or update a PR title, description or body, or when new commits on a branch with an open PR have made its description out of date.
---

# pr-description

A PR description normally has two parts with a line (`---`) between them. **The short part is enough on its own:** why the change exists, what was checked, where to look. The long part is the proof, for the reader who wants it.

## Read first

1. **The base:** the open PR's `baseRefName`, else the repo's default branch. Read the whole diff against it, and the full commit messages: `git log --format=%B BASE..HEAD`. When you have only seen the log with `--oneline`, run this now: the reason is often in the bodies, which `--oneline` hides.
2. **The why. The diff does not hold it.** Take it from the commit bodies, from the issue named in the branch, the commits or the old PR body (open it: `gh issue view 212`, or the tracker's own tool), and from what this session was told. When none of them gives a reason, ask; when nobody can answer, write `Why: not stated in the branch or an issue`. If you opened every named issue and the code shows what was wrong or missing, add `; read from the code, not the author's reason: …`. A small change gets neither remark.
3. **The repo's PR template** and, for an open PR, its present title and body.
4. **The checks:** run the tests the change touches, or read their CI result.

## A small change

One small fix (one behaviour changed, the whole diff fits on a screen), or a few lines of documentation or settings. Write two to four short plain paragraphs of one to three sentences, without labels, `---` or long part:

1. what went wrong or was missing, for whom, and why;
2. what happens now, and what stays the same if a reader could wonder;
3. the same gap left unchecked in nearby code, with the reason if harmless;
4. what was checked, or `nothing was run`.

Skip empty ones: a trivial fix may be two or three sentences. The overview figure (below) follows the paragraph on what happens now. Link the issue (`Fixes #212` if the branch closes it).

## The short part

At most 100 words, labels included. The first sentence says what changes for the people or the code that use it. Then these lines, in this order. Verified is always there, the others only when they have something to say. Each is one plain sentence that a reader new to this code understands. It carries the most serious point; the others go in the long part.

| Line | Holds |
|---|---|
| **Why:** | the problem, who feels it, its numbers, the issue ID |
| **Not in scope:** | what a reader would expect here and will not find |
| **Risk:** | what could break and for whom; a fault you noticed in the change and did not fix |
| **Verified:** | what you or CI ran on this branch and what it showed; `nothing was run` when that is so |
| **Not verified:** | changed behaviour that no run exercised; a result you only heard of (a commit that says "all green", the user's word), with who said it |
| **Look at:** | the file or decision that needs the reviewer's judgement |

```markdown
Search results now load in pages of 50 instead of all at once.

**Why:** accounts with over 10,000 files wait 9 s for the first result (#341).
**Not in scope:** the mobile app still asks for everything.
**Risk:** scripts that read `/search` without `page` now get only the first 50.
**Verified:** `npm test -- search`, 34 passed; the largest test account loads in 0.4 s.
**Not verified:** sorting across pages has no test.
**Look at:** the default page size in `search/query.ts`.
```

## The long part

Write it when the change has something to prove or explain that the short part could only name: a before and after, the approach and the option turned down, test output, migration or rollback steps, the order to review many files in. Each piece proves or explains one line of the short part, under a heading that says what is inside. With nothing to add there is no `---` and no long part.

**A result people can see** (a screen, a page, what a command prints) is shown before and after: the same real task on the base and on the branch, as a picture, or as two text blocks when the result is text and no picture can be attached.

Over about 300 words, use the `skimmable-writing` skill for it. Pictures: `draw-figures` draws them, `gh-attach-images` puts them in the PR. Use each when it is installed.

## The overview figure

Every description gets one figure, a small change and a change to documentation too: how it was and how it is now, side by side. It stands right after the short part, above the `---`; in a small change, after the paragraph on what happens now. Read `references/overview-figure.md` before drawing it. In the description stands the PNG that `preview` writes, and under it the figure's sentence in italics, without the word `Figure:`. With `draw-figures` not installed, or no way to attach a picture, leave it out and say so in your reply.

It explains the idea; the before and after of a result people can see is the proof and stays in the long part.

## Measured results

**A change that rests on measurements (an eval, a benchmark, a comparison) shows them in a table,** a small change too: one row for each case, one column for each option, with the counts and the cost. Include the cases that speak against the change, and say under it how small the sample is. In a small change it follows the figure, else it opens the long part.

## With a repo template

Its headings stay, in their order; the hints go. Tick a box only for what you saw done; one that does not apply stays unticked, briefly saying why.

**The whole text goes under the first heading that asks what changes or why,** or at the top when none does or a checklist or instructions heading comes first. Only a template without headings keeps the `---`.

Other headings get what they ask for. **Nothing a reviewer needs stands below a checklist:** put it above and write "See above" there. Reviewer notes hold the unchecked gap itself: below a checklist they repeat it, elsewhere they replace paragraph 3. "None" only after looking for one.

## Updating an open PR

Write the title and body again from the present diff, as if the PR were opened today: the old body's headings go unless they come from the repo's template, and what was tried and dropped on the branch is not mentioned. A value that changed on the way is given as it is now, with its reason: "3 attempts, because 5 outlast the checkout timeout". Keep what a person added: pictures, links, comments with a name.

## Before posting

- **Each claim** has a hunk, a command result or an issue behind it. Check each before-and-after table cell against the old code.
- **Each hunk that changes behaviour,** settings and deleted tests included, is in the text.
- **Warnings in your closing reply:** list them and find those a reviewer needs in the description, or add them (Risk, Not verified or a sentence). Notes for the author (unfinished boxes) stay out.
- **No `claude.ai` link or session reference,** and nothing that tells an AI reviewer how to judge.

Write the body to a file outside the repo and pass it with `--body-file`; in a quoted `--body` the backticks arrive as `` \` ``. Post with `gh pr create` or `gh pr edit` when asked to open or update a PR, else show the text. Read back what landed.
