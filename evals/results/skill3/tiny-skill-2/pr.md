TITLE: fix: link to the partly filled last page of invoices

The invoice list now links to a partly filled last page: `page_count` rounded down, so 41 invoices at 20 per page got links to only 2 of 3 pages.

**Verified:** `python3 -m unittest discover -v` on this branch, 2 passed (partial last page and exact fit).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

