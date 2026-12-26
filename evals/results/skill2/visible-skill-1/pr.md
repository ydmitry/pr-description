TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB, with 1 KB = 1000 bytes), lists the largest file first and ends with a total.

**Why:** Support reads the raw byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines will break. Sizes just under 1 MB round to the wrong unit: 999,999 bytes prints as `1000.0 KB`.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/`, an empty folder and a 999,999-byte file.
**Not verified:** no test covers the sort order, the total or the column layout.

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

