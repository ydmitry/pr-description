TITLE: Show readable file sizes, largest first, with a total

The report now lists files largest first, with readable sizes (1 KB = 1000 bytes) and a total line.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** `total` leaves out subfolders, so a folder whose data sits in subfolders looks small.
**Verified:** `python3 -m unittest`, 1 passed; ran the report on `sample/` before and after.
**Not verified:** no test covers the sort order, alignment or total.
**Look at:** whether scripts parse the old `name bytes` output, which this changes.

---

### `python3 foldersize.py sample`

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

### Limits of the size format

- MB is the largest unit: 5,000,000,000 bytes shows as `5000.0 MB`.
- Rounding does not move up a unit: 999,999 bytes shows as `1000.0 KB`.

