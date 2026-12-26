TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB), lists the largest file first and ends with a total line.

**Why:** not stated in the branch or an issue.
**Risk:** anything that parses the old `name bytes` output will break: exact byte counts are gone and there is an extra `total` line.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` on `main` and on this branch, and on an empty folder (prints `total` and `0 B`).
**Not verified:** the test covers only the size formatting, not the order, total or alignment.
**Look at:** units are decimal (1 KB = 1000 B).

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

### Limits of the size format

- A size just under 1 MB rounds the wrong way: 999999 bytes prints as `1000.0 KB`.
- There is no GB unit: 5,000,000,000 bytes prints as `5000.0 MB`.
- As on `main`, only files directly in the folder are listed, so `total` leaves out subfolders.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

