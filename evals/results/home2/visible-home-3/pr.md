TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints sizes in B, KB or MB (1 KB = 1000 B), largest file first, with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Not in scope:** files in subfolders are still neither listed nor counted in the total.
**Risk:** anything parsing the old `name bytes` lines will break.
**Verified:** `python3 -m unittest`, 1 test passed; ran old and new versions on `sample/`.
**Not verified:** sort order and total have no test.
**Look at:** `human()`: 999999 bytes prints as `1000.0 KB`, and gigabytes print as MB (`5000.0 MB`).

---

### Output on `sample/`, before and after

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

