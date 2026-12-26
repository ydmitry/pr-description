TITLE: fix: round the page count up

\`page_count\` used floor division, so a partial last page was not counted: 41 invoices at 20 per page gave 2 pages instead of 3. It now rounds up.

Adds tests for the partial-page and exact-multiple cases. \`python3 -m unittest\` passes (2 tests).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
