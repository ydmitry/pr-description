TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB), lists the largest file first and ends with a total.

**Why:** support reads the byte counts as KB and tells customers to delete the wrong file.
**Not in scope:** files in subfolders are still neither listed nor counted in the total.
**Risk:** anything that parses the old `name bytes` lines will break.
**Verified:** `python3 -m unittest`, 1 passed; ran on `sample/` on this branch and `main`.
**Not verified:** sorting, column alignment and the total have no test.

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

### Units

1 KB is 1000 bytes. MB is the largest unit, so a 5 GB file prints as `5000.0 MB`.

