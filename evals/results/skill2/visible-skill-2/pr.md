TITLE: Print readable file sizes, largest first, with a total

`python3 foldersize.py FOLDER` now prints sizes in B, KB or MB, lists the largest file first and ends with a total.

**Why:** support reads the raw byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines will break. Units are 1000-based, and a 999,950-byte file prints as `1000.0 KB`.
**Verified:** `python3 -m unittest`, 1 passed; ran the command on `sample/` (below) and on an empty folder (`total  0 B`).
**Not verified:** no test covers the ordering, the column layout or the total.

---

### Output on `sample/`

Before (`main`):

```text
access.log 48213
notes.txt 731
video.bin 2310400
```

After (this branch):

```text
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

