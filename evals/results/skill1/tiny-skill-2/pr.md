TITLE: fix: include the partial last page of invoices

The invoice list now links to the last, partly filled page: `page_count` rounded down, so 41 invoices at 20 per page gave 2 pages and the 41st had no page link.

**Verified:** `python3 -m unittest discover -s tests -t .`, 2 passed, covering 41 and 40 invoices at 20 per page.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

