TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints sizes in B, KB or MB, lists the largest file first and ends with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Not in scope:** files in subfolders are still neither listed nor counted in the total.
**Risk:** anything that parses the old `name bytes` lines will break: exact byte counts are gone, and there is a new `total` line.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` on `main` and on this branch (below).
**Not verified:** no test covers the ordering, alignment or total; an empty folder was not run.

---

### Output on `sample/`

Before:

```
access.log 48213
notes.txt 731
video.bin 2310400
```

After:

```
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

### Units

1 KB is 1000 bytes. MB is the largest unit, so 5 GB prints as `5000.0 MB`. Sizes just under 1,000,000 bytes round to `1000.0 KB`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

