TITLE: Print readable file sizes, largest first

`foldersize.py` now prints readable sizes (B, KB, MB), largest file first, in aligned columns with a total line.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` output will break.
**Verified:** `python3 -m unittest`, 1 test passed; ran old and new versions on `sample/`.
**Not verified:** no test covers the sorting, alignment or total line.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB, so 2.5 GB prints as `2500.0 MB`; 999,999 bytes prints as `1000.0 KB`.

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

