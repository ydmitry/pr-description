TITLE: Print readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes, largest file first, with a total at the end.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines, or expects name order, will break.
**Verified:** `python3 -m unittest` passed (1 test); I compared output on `sample/` before and after.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB.

---

## Before and after: `python3 foldersize.py sample`

Before:

```text
access.log 48213
notes.txt 731
video.bin 2310400
```

After:

```text
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

## Edges of the unit formatting

- 5,000,000,000 bytes prints as `5000.0 MB`, since there is no GB unit.
- 999,960 bytes prints as `1000.0 KB` instead of `1.0 MB`, because the unit is chosen before rounding.
- An empty folder prints only `total        0 B`.

The unit test covers `human()` for one value each in B, KB and MB. It does not cover ordering, column alignment or the total.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

