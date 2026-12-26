# The overview figure

One figure that shows what the change does before a reviewer reads the diff. `draw-figures` draws and checks it: read that skill first. This file says what to draw.

**Always two halves: before and now.** Head them with those words, or with `main` and `this branch`. Both halves show the same thing in the same place and at the same size, so that the eye goes straight to what differs. The difference is the one part with a strong colour.

## What to draw in each half

Take the first that fits the change:

| The change is about | Draw | Example |
|---|---|---|
| something people see: a page, a screen, what a command prints | that thing, simplified: grey bars for the text nobody has to read, the real words, file names and line numbers where it differs | `before-now-screen.png` |
| when things happen: waiting, order, a crash, a retry | two lines of time under one scale, with the same moments marked in both | `before-now-time.png` |
| what is kept, passed on or lost | the holder with its named parts, full in one half and empty in the other | |
| who does a step, or whether it runs at all | one everyday object, twice, that works the same way: two lamps, one of them off | `before-now-object.png` |

**Not a flow chart.** When the draft is boxes joined by arrows from top to bottom, take the last row instead.

**Not one big scene** that shows only how it is now: without the old state beside it nobody sees what changed.

## Keep it easy to scan

- The `Figure:` line says both states in a sentence: "Before, the lock made the resume fail. Now the resume removes it and goes on."
- One idea. The other parts of the change stay in the text.
- Labels of one to four words, each of which stands in the description too.
- Red only for what fails, green only for what works, grey for what did not change.

Look at the preview once: with every word covered, is it still clear which half is better, and why?
