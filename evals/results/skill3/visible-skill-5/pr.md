TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints sizes in B, KB or MB, largest file first, with a total.

**Why:** Support reads the byte counts as KB and tells customers to delete the wrong file.
**Risk:** anything that parses the old `name bytes` lines will break, because order, spacing and units changed and a `total` line was added.
**Verified:** `python3 -m unittest` ran 1 test, which passed; `foldersize.py` on `sample/` printed the output below.
**Not verified:** the sorting, alignment and total have no automated test.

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

Units are decimal (1 KB = 1000 B). Calling `human()` directly shows two limits:

- A size just under a unit boundary rounds up without changing unit: 999999 bytes prints as `1000.0 KB`.
- MB is the largest unit: 5,000,000,000 bytes prints as `5000.0 MB`.

