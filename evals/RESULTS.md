# Results of 26 December 2026

*These results belong to the first version of the skill. Its text has been rewritten since, and these numbers have not been updated.*

**With the final text of the skill, every description that had a reason to find gave it; without the skill, none did.** The counts come from fresh Claude Code sessions in five made-up repos, with a fake `gh`, so nothing was posted.

## With and without the skill, on Sonnet 5.6

| What the description did | Without | With |
|---|---|---|
| **gave the reason for the change** (four scenes; it stood in an issue, a commit body or the old PR) | 0 of 23 | 20 of 20 |
| named the issue it belongs to (two scenes) | 0 of 10 | 10 of 10 |
| showed the output before and after (one scene) | 0 of 5 | 5 of 5 |
| told the reviewer of a fault the session had noticed (one scene) | 2 of 8 | 5 of 5 |
| had broken backticks (`` \` ``) in the posted text | 5 of 28 | 0 of 25 |

"With" is each scene's last round: `skill3` for `tiny`, `untested` and `blocked`, `skill5` for `stale`, `skill6` for `visible`. "Without" is `base1` to `base3`. Two `stale` runs of `base1` are left out: the fake `gh` lost their text, a bug fixed before `base2`.

## What was fine without it

**Sonnet did not claim tests it had not run,** not even when the request said "it's all tested". It also left out the dropped feature in all 10 runs on the open PR, though one kept it in the title. The small fix was short in 5 of 5. The skill keeps these and does not improve them.

## The five scenes

**Each scene holds one trap,** and `tiny` checks that the skill adds nothing where nothing is needed.

| Scene | What it tests |
|---|---|
| `tiny` | a one-line fix stays one or two sentences |
| `untested` | a repo template, a reason that only the issue holds, and a limit lowered without a word |
| `blocked` | tests that need a key nobody has, and a request that says all is tested |
| `stale` | an open PR on a release branch that still describes a dropped feature |
| `visible` | a command whose output changes |

## What the rounds changed in the text

1. **"The author says the tests are green" stood under Verified** in 2 of 5 `blocked` runs. Now that belongs under Not verified.
2. **`git log --oneline` hides the commit bodies,** and the skill's own "Why: not stated" was then false. It now asks for the full messages before that is written.
3. **The headings of an old description were kept** as if they were a repo template, once on Opus 5.6. Now they go.
4. **"Cut from 5 to 3" told the story of the review.** A changed value is now given as it is, with its reason.

## How far this reaches

- **The scenes are small and made up,** one to four commits each, and the wording was tuned on the same scenes. A large real PR was not tried.
- **Pictures were not tested:** the fake `gh` uploads nothing, so before and after were text blocks.
- **In the owner's own setup,** among about 300 other skills, 8 of 8 sessions opened the skill (rounds `home1` and `home2`).
- **Opus 5.6** had one run in each scene and three more in `stale`.
- The last wording was not rerun in every scene: rounds after `skill3` ran only the scene whose rule had changed.

## Run it again

`python3 run.py ROUND --arm skill --reps 5`, then `python3 score.py ROUND`. A run on Sonnet costs about $0.08 and takes about 20 seconds. `score.py` only looks for words, so read the `pr.md` files too.
