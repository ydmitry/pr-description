TITLE: fix: round the page count up

The invoice list now links to the last page when it is only partly full: the page count was rounded down, so 41 invoices at 20 per page got 2 page links instead of 3.

**Verified:** `python3 -m unittest discover -s tests -v` on this branch: 2 tests passed, covering 41 and 40 invoices at 20 per page.

