TITLE: fix: include the partial last page in invoice page links

The invoice list now links to the last page when it is only partly full: `page_count` rounded down, so 41 invoices at 20 per page got 2 page links instead of 3.

**Verified:** `python3 -m unittest discover -s tests`, 2 passed (41 and 40 invoices at 20 per page).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

