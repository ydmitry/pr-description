# pr-description: design

2026-12-26. Status: approved by the owner and built the same day. Results: `evals/RESULTS.md`.

## Intent

A skill that writes or refreshes a pull request's title and description, for human reviewers and for the agents that read it (AI reviewers now, coding agents mining history later). A reviewer who reads only the short part knows why the change exists, what was checked and where to look.

Source: the owner's report "PR Descriptions for Humans and Agents" (December 2026).

## Decided by the owner

- The body is a short part, a line (`---`), then a long part.
- Instructions only: one `SKILL.md`, no check script.
- The skill lives in a private repo.

## The output

**Title:** what the change does, imperative, in the shape the repo's recent commits or PR titles have.

**Short part,** always there, about 100 words at most. A first sentence with the change and its effect, then only those of these lines that have content:

| Line | Holds |
|---|---|
| Why | the problem and who feels it, with the real issue ID |
| Not in scope | what a reader could expect here and will not find |
| Risk | what could break, and for whom |
| Verified | what was run and what it showed, from this session or CI |
| Not verified | what was not checked; required whenever behaviour changed and part of it was not exercised |
| Look at | where the reviewer's attention is wanted |

**Long part,** only when there is something to prove or explain: before/after picture, approach and the rejected alternative, evidence, migration or rollback, review order. Over about 300 words it follows `skimmable-writing`; pictures come from `draw-figures` and go up with `gh-attach-images`. Each is used when installed.

**Tiny change:** one or two sentences and a Verified line. No `---`, no long part.

**Repo template:** its headings stay in their order. The short part goes under the first one, evidence under the testing one, placeholder text is removed.

## How it works

1. Find the real base: the PR's `baseRefName`, else the repo's default branch. Read the whole diff and log against it, the existing body, the template, and the issue named by the branch.
2. Take the why from the session, the issue or the commits. If none gives it, ask, or say it is not known when nobody can answer.
3. Write the body to a file.
4. Read it back against the diff, both ways: every claim has a hunk or a command result behind it, and every substantive hunk is covered by a claim.
5. Post with `gh pr create` or `gh pr edit` when the request was to open or update a PR. Otherwise show the text.

A refresh rewrites the body to the final state of the branch. It keeps what a person added (pictures, links, answers) and does not narrate the review.

## Non-goals

Committing, pushing, CI, reviewing the code, release notes. `pr-ship` stays archived and untouched.

## Anti-goals

- A list of files or a retelling of the diff.
- "Tests pass" with no run behind it, or ticked checkboxes nobody executed.
- Text aimed at steering an AI reviewer, or hidden in HTML comments.
- `claude.ai` links or session references.

## Approaches

1. **Instructions only (picked by the owner).** Simplest; nothing mechanical catches a short part that grows.
2. Instructions plus a check script. Catches length, filler and missing headings; more to maintain.
3. `pr-ship` revived with a new description section. One command, but ties the text to one way of shipping.

Forking Sentry's `pr-writer` was ruled out: its current text tells the agent to ignore repo templates and to omit routine validation. Its diff inspection and refresh rules are adapted, with credit (Apache-2.0).

## Repo

Private `ydmitry/pr-description`: `skills/pr-description/SKILL.md`, a short `README.md`, a `NOTICE` for the Sentry credit, `evals/` with the scenarios and results. Linked into `~/.claude/skills/pr-description`. Commits use the GitHub no-reply address.

## Proof that it works

Fresh Claude Code sessions on Sonnet, with and without the skill, in made-up repos under `/private/tmp` with a fake `gh`, so nothing is posted. Five runs a side for each scenario:

1. A one-line fix: does it stay tiny?
2. A feature with a repo template, where the tests were never run: does it say so?
3. An open PR whose description claims a change that was later dropped: is the claim gone?

The runs without the skill come first, and the wording answers what goes wrong in them. Ceiling: 30 runs at about $0.40, the measured price of a longer `/explain-well` session on Sonnet, so about $12 a round.

## Left to the builder

Wording, the example, the exact trigger phrases in the description.
