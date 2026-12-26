TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB), largest file first, with a total line.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** scripts that parse the old `name bytes` lines will break.
**Verified:** `python3 -m unittest`, 1 test passed; ran old and new versions on `sample/`.
**Not verified:** sorting, total and empty folders have no test.
**Look at:** units are decimal (1 KB = 1000 bytes), and the total leaves out subfolders.

---

## Before and after on `sample/`

`main`:

```
access.log 48213
notes.txt 731
video.bin 2310400
```

This branch:

```
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

## Rounding and large sizes

`human(999960)` gives `1000.0 KB` rather than `1.0 MB`. There is no GB unit, so 2,000,000,000 bytes shows as `2000.0 MB`.

