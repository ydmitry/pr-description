TITLE: fix: round the page count up

`page_count` used floor division, so a partial last page was dropped: 41 invoices at 20 per page gave 2 pages instead of 3, and the listing had no link to the last one.

It now rounds up. Adds tests for the partial-page and exact-multiple cases; both pass locally (`python3 -m unittest discover -s tests -t .`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
