TITLE: fix: include the last partial page in invoice page links

The invoice page links now include a final, partly filled page: `page_count` rounded down, so 41 invoices at 20 per page got links to only 2 of 3 pages.

**Verified:** `python3 -m unittest discover -s tests -t .`, 2 passed (41 and 40 invoices at 20 per page).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

