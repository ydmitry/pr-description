TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints sizes in B, KB or MB, lists the largest file first and ends with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines will break, since the layout, order and last line all changed.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` before and after.
**Not verified:** no test covers the ordering, alignment or total.
**Look at:** units are multiples of 1000, not 1024, and stop at MB.

---

### Output on `sample/`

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

### Unit edges
- Sizes of 1 GB and up stay in MB: 2 GB prints as `2000.0 MB`.
- Rounding happens after the unit is chosen, so 999,999 bytes prints as `1000.0 KB`.

