TITLE: Show readable file sizes, largest first, with a total

The size report now shows readable units, lists the largest file first and ends with a total.

**Why:** Support reads the byte counts as KB and tells customers the wrong file to delete.
**Risk:** anything that parses the old `name bytes` lines will break, and exact byte counts are no longer printed.
**Verified:** `python3 -m unittest`, 1 passed; ran the command on `sample/` before and after, and on an empty folder.
**Not verified:** the test covers unit formatting only, not sort order, alignment or the total.
**Look at:** units are decimal (1 KB = 1000 B) and stop at MB.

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

### Unit limits

- 5,000,000,000 bytes prints as `5000.0 MB`.
- 999,960 bytes prints as `1000.0 KB` rather than `1.0 MB`, because the unit is chosen before rounding.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

