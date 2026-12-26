TITLE: fix: link to the last, partly filled invoice page

The invoice list now links to the last, partly filled page: `page_count` rounded down, so 41 invoices at 20 per page got links to only 2 pages, leaving the 41st without one.

**Verified:** `python3 -m unittest` on this branch, 2 passed (41 invoices give 3 pages, 40 give 2).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

