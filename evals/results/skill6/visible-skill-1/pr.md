TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes, largest file first, with a total line.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** Anything that parses the old `name bytes` lines will break.
**Verified:** `python3 -m unittest` passed (1 test); I ran old and new versions on `sample/`, and the new one on an empty folder.
**Look at:** Units are decimal (1 KB = 1000 bytes) and stop at MB.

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

### Limits of the units

- 5,000,000,000 bytes prints as `5000.0 MB`.
- 999,999 bytes prints as `1000.0 KB`, not `1.0 MB`.

The unit test covers only the conversion to B, KB and MB. Ordering and the total line have no test.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

