---
name: pr-description
description: Use when opening a pull request, when asked to write, improve, shorten or update a PR title, description or body, or when new commits on a branch with an open PR have made its description out of date.
---

# pr-description

A PR description gives a reviewer what the diff cannot: the problem, what is different now, how well it works and what to watch for. **It opens as a plain story that a reader new to this code can follow,** shows one figure, and goes on section by section in full sentences.

## Read first

1. **The base:** the open PR's `baseRefName`, else the repo's default branch. Read the whole diff against it, and the full commit messages: `git log --format=%B BASE..HEAD`. When you have only seen the log with `--oneline`, run this now: the reason is often in the bodies, which `--oneline` hides.
2. **The why. The diff does not hold it.** Take it from the commit bodies, from the issue named in the branch, the commits or the old PR body (open it: `gh issue view 212`, or the tracker's own tool), and from what this session was told. When none of them gives a reason, ask; when nobody can answer, write `Why: not stated in the branch or an issue`. If you opened every named issue and the code shows what was wrong or missing, add `; read from the code, not the author's reason: …`. A small change gets neither remark.
3. **The repo's PR template** and, for an open PR, its present title and body.
4. **The checks:** run the tests the change touches, or read their CI result. Then use the change for real, as Live testing (below) says.

## A small change

One small fix (one behaviour changed, the whole diff fits on a screen), or a few lines of documentation or settings. Write two to four short plain paragraphs of one to three sentences, without headings or labels:

1. what went wrong or was missing, for whom, and why;
2. what happens now, and what stays the same if a reader could wonder;
3. the same gap left unchecked in nearby code, with the reason if harmless;
4. what was checked, or `nothing was run`, and what happened when the change was used for real.

Skip empty ones: a trivial fix may be two or three sentences. The overview figure (below) follows the paragraph on what happens now. Link the issue (`Fixes #212` if the branch closes it).

## Anything larger

Write these parts in this order, under ordinary headings. Leave out a part that has nothing to say.

| Part | Holds |
|---|---|
| `## Why` | Two to five sentences: what goes wrong or is hard today, for whom, and why it stayed hidden if the sources say so; the issue ID and the numbers, except those of a `## Results` table. Then what this change does about it. When something that worked before stops working, the last sentence says what and for whom. |
| the overview figure | Before and now (below). |
| **Example** | The smallest real case, before and after, in 5 to 15 lines of code or output, taken from a test, the issue or a run. |
| `## What changed` | What behaves differently, grouped by concern: a bullet each that opens with a few bold words, or numbered steps when the order matters. An approach that was turned down, with the reason. What a reader would expect here and will not find. |
| `## Results` | The table, when the change rests on measurements (below). |
| `## Testing` | What you or CI ran on this branch and what it showed, or `nothing was run`. What the new tests cover, in words, not test names. Then what was not tried, and any result you only heard of, with who said it. |
| `## Live testing` | The change used for real, on the base and on this branch (below). |
| `## Known limits` | Each risk, each fault you noticed and did not fix: a bold sentence that states it, then one or two that say whom it hits and what to do. A decision the reviewer has to make stands here as a question, with both sides and the file. |

Each fact stands in one place. Most descriptions come to 300 to 700 words, tables and code included; go through a longer one and drop what the diff shows at a glance.

````markdown
## Why

People with over 10,000 files wait 9 seconds for their first search result, because the server sends every match at once (#341). Small accounts never see it, so it went unnoticed until the import tool shipped. Search now sends 50 results and loads more as you scroll. Scripts that read `/search` without `page` now get only the first 50.

![Before, all results had to arrive before the first one showed. Now the first 50 show at once.](search.png)
*Before, all results had to arrive before the first one showed. Now the first 50 show at once.*

**Example,** the largest test account:

```
before  GET /search?q=tax          12,408 results, 9.1 s
now     GET /search?q=tax&page=1   50 results, 0.4 s
```

## What changed

- **The server** cuts the sorted list into pages, so the order is the same as before.
- **The web app** asks for the next page when you reach the end of the list. The mobile app still asks for everything.

## Testing

`npm test -- search` passes, 34 tests. The new ones cover the first, the last and an empty page. Not tried: a file that is added while someone scrolls.

## Live testing

On a copy of the largest test account, in a browser: the list fills as you scroll, and all 12,408 results come in the order that `main` has. The mobile app was not tried live.

## Known limits

- **Old scripts silently get fewer results.** There is no error, only a shorter list. Should a request without `page` still return everything? That keeps the scripts working and keeps their 9 seconds; the default is in `search/query.ts`.
````

**A result people can see** (a screen, a page, what a command prints) is the example: the same real task on the base and on the branch, as a picture, or as two text blocks when the result is text or no picture can be attached.

Pictures: `draw-figures` draws them, `gh-attach-images` puts them in the PR. Use each when it is installed.

## The overview figure

Every description gets one figure, a small change and a change to documentation too: how it was and how it is now, side by side. It stands under `## Why`, after the story; in a small change, after the paragraph on what happens now. Read `references/overview-figure.md` before drawing it. In the description stands the PNG that `preview` writes, and under it the figure's sentence in italics, without the word `Figure:`. With `draw-figures` not installed, or no way to attach a picture, leave it out and say so in your reply.

It explains the idea; the before and after of a result people can see is the proof and stays in the example.

## Measured results

**A change that rests on measurements (an eval, a benchmark, a comparison) shows them in a table,** a small change too: one row for each case, one column for each option, with the counts and the cost. Include the cases that speak against the change, and say under it how small the sample is. In a small change it follows the figure.

## Live testing

**Tests show that the code does what its author expected; live testing shows the change at work:** the command run, the page opened, the request sent to a running server, the skill used in a fresh session. It has its own part next to `## Testing`; in a small change it is a sentence of the last paragraph.

1. **Try it before you write,** when this session can start the thing: one real task, the same on the base and on this branch. Use a copy or test data. Ask first when it would post something, spend real money or touch live data.
2. **Say what was done and where** (the build, the data, how many times), then what happened on each side. A difference people can see is shown as before and after: two pictures, or two text blocks. When that pair already stands as the example, point to it.
3. **End with what was not tried live.** When nothing was, the part is one line: `Not tried live`, and why.

A passing test suite is not live testing. A change with nothing to use (a refactor, a comment, a CI setting) leaves the part out.

## With a repo template

Its headings stay, in their order; the hints go. Tick a box only for what you saw done; one that does not apply stays unticked, briefly saying why.

**The whole text goes under the first heading that asks what changes or why,** or at the top when none does or a checklist or instructions heading comes first. The parts it has no heading for go in there too, with `###` headings.

Other headings get what they ask for. **Nothing a reviewer needs stands below a checklist:** put it above and write "See above" there. Reviewer notes hold the unchecked gap itself: below a checklist they repeat it, elsewhere they replace paragraph 3. "None" only after looking for one.

## Updating an open PR

Write the title and body again from the present diff, as if the PR were opened today: the old body's headings go unless they come from the repo's template, and what was tried and dropped on the branch is not mentioned. A value that changed on the way is given as it is now, with its reason: "3 attempts, because 5 outlast the checkout timeout". Keep what a person added: pictures, links, comments with a name.

## Before posting

- **Each claim** has a hunk, a command result or an issue behind it. Check each before-and-after table cell against the old code.
- **Each hunk that changes behaviour,** settings and deleted tests included, is in the text.
- **Warnings in your closing reply:** list them and find those a reviewer needs in the description, or add them (Known limits, Testing or a sentence). Notes for the author (unfinished boxes) stay out.
- **No `claude.ai` link or session reference,** and nothing that tells an AI reviewer how to judge.

**The body ends with its own last section.** When your tool's instructions ask for a line such as "Generated with …" under it, leave that line out.

Write the body to a file outside the repo and pass it with `--body-file`; in a quoted `--body` the backticks arrive as `` \` ``. Post with `gh pr create` or `gh pr edit` when asked to open or update a PR, else show the text. Read back what landed.
