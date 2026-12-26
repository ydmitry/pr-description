TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes, largest file first, then a total.

**Why:** Support reads byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything parsing the old `name bytes` output will break.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` before and after.
**Not verified:** sorting and the total have no automated test.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB, so 5 GB shows as `5000.0 MB`.

---

### Output of `python3 foldersize.py sample`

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

### Rounding at the unit boundary

`human(999999)` returns `1000.0 KB` rather than `1.0 MB`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

