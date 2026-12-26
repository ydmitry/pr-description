TITLE: fix: include the partial last page in invoice page links

The invoice list now links to the last, partly filled page: `page_count` rounded down, so 41 invoices at 20 per page got 2 page links instead of 3.

**Verified:** `python3 -m unittest`, 2 passed, covering a partial last page (41/20) and an exact fit (40/20).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

