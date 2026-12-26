TITLE: fix: link to the last, partly full page of invoices

The invoice list now links to its last page when that page is only partly full. `page_count` rounded down, so 41 invoices at 20 per page got two page links and the 41st invoice had none.

**Verified:** `python3 -m unittest discover -s tests`, 2 passed: 41 invoices give 3 pages, 40 give 2.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

