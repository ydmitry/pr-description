TITLE: Print readable sizes, largest first, with a total

`foldersize.py` now prints readable sizes, lists the largest files first and ends with a total line.

**Why:** not stated in the branch or an issue.
**Not in scope:** files in subfolders are still not listed or counted in the total.
**Risk:** scripts that parse the old `name bytes` lines will break, since exact byte counts are no longer printed.
**Verified:** `python3 -m unittest`, 1 test passed; ran it on `sample/` and an empty folder.
**Not verified:** the test covers only size formatting, not sort order or the total line.

---

## Before and after on `sample/`

`main`:

```
access.log 48213
notes.txt 731
video.bin 2310400
```

This branch:

```
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

## Unit limits

Units are decimal (1 KB = 1000 B) and stop at MB, so 1,500,000,000 bytes prints as `1500.0 MB`. Rounding at the boundary also means 999,999 bytes prints as `1000.0 KB`, not `1.0 MB`. This is not fixed in this branch.

