TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB), lists the largest file first and ends with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Not in scope:** there is no GB unit, so 5 GB prints as `5000.0 MB`.
**Risk:** anything that parses the old `name bytes` lines will break, since exact byte counts are no longer printed.
**Verified:** `python3 -m unittest` passed (1 test), and a run on `sample/` gave the output below.
**Look at:** the units are decimal (1 KB = 1000 B), not 1024.

---

### Output of `python3 foldersize.py sample`

Before (`main`):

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

### Limits of the formatting and tests

- Sizes from 999,950 to 999,999 bytes print as `1000.0 KB` instead of `1.0 MB`.
- The unit test covers `human()` for B, KB and MB. Sort order and the total line have no test; they were checked only by the run above.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

