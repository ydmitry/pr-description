TITLE: Print readable sizes, largest first, with a total

`foldersize.py` now prints sizes as B, KB or MB, largest file first, with a total at the end.

**Why:** support reads the raw byte counts as KB and tells customers the wrong file to delete.
**Risk:** a script that reads the old `name bytes` lines will break: the numbers are rounded, the order changed and there is a `total` line.
**Verified:** `python3 -m unittest`, 1 test passed; a run on `sample/` gave the output below.
**Not verified:** sorting, alignment and the total have no automated test; I only checked them by eye on `sample/`.

---

### Output of `python3 foldersize.py sample`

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

- Units are decimal: 1 KB is 1000 bytes.
- MB is the largest unit, so 5 GB prints as `5000.0 MB`.
- Sizes just under 1 MB can round up to `1000.0 KB` (999,960 bytes does).

