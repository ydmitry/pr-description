TITLE: fix: link to the partly filled last page of invoices

The invoice list now links to the last page when it is only partly full: the page count was rounded down, so 41 invoices at 20 per page got links to 2 pages instead of 3.

**Verified:** `python3 -m unittest discover` on this branch, 2 tests passed, covering 41 and 40 invoices at 20 per page.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

