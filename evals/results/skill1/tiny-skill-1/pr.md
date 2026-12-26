TITLE: fix: include the partial last page in invoice page links

The invoice page links now include a partly filled last page: `page_count` rounded down, so 41 invoices at 20 per page got links to only 2 of 3 pages.

**Verified:** `python3 -m unittest discover`, 2 passed, covering 41 and 40 invoices at 20 per page.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

