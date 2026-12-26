TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (KB, MB), largest file first, with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines will break, and the total leaves out files in subfolders.
**Verified:** `python3 -m unittest`, 1 test passed; ran `main` and this branch on `sample/`.
**Not verified:** no test covers the sorting, total or alignment.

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

### Limits of the new format

- Units are decimal (1 KB = 1000 B), and exact byte counts are no longer printed.
- Sizes just under 1 MB round up to `1000.0 KB` (999999 bytes, for example).

