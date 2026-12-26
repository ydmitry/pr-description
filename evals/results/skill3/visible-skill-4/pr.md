TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes, largest file first, with a total at the end.

**Why:** Support reads byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything parsing the old `name bytes` lines will break, since the layout changed and a `total` line was added.
**Verified:** `python3 -m unittest`, 1 passed; ran on `sample/` before and after.
**Not verified:** sorting, alignment, the total and empty folders have no test.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB.

---

### Output on `sample/`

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

### Limits of the units

Calling `human()` directly, 5,000,000,000 bytes gives `5000.0 MB`, and 999,960 bytes gives `1000.0 KB` rather than `1.0 MB`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

