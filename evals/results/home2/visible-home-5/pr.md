TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (KB, MB, 1 KB = 1000 bytes), largest file first, with a total line.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything parsing the old `name bytes` lines will break; sizes just under a unit boundary print oddly (999,999 bytes shows as `1000.0 KB`).
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` before and after.
**Not verified:** the test covers unit formatting only, not ordering, alignment or the total.

---

### `python3 foldersize.py sample`, before and after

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

MB is the largest unit, so 3,000,000,000 bytes prints as `3000.0 MB`.

