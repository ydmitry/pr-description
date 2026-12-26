TITLE: fix: count the partly filled last page

`page_count` now rounds up, so a partly filled last page is counted: 41 invoices at 20 per page give 3 pages instead of 2.

**Verified:** `python3 -m unittest` on this branch, 2 tests passed (a partial last page and an exact fit).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

