TITLE: Show readable file sizes, largest first, with a total

`foldersize.py` now prints readable sizes (B, KB, MB; 1 KB = 1000 B) in aligned columns, largest file first, with a total at the end.

**Why:** not stated in the branch or an issue.
**Risk:** anything that parses the old `name bytes` lines will break. When every file name is shorter than `total`, the columns do not line up.
**Verified:** `python3 -m unittest`, 1 passed; ran the script on `sample/` on `main` and on this branch.
**Not verified:** the one test covers unit formatting only, not the ordering, total or alignment.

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

### Edge cases run on this branch

| Input | Output |
|---|---|
| a folder holding only a 1-byte file `a` | the `a` row and the `total` row are misaligned (below) |
| 999,999 bytes | `1000.0 KB` rather than `1.0 MB` |
| 5,000,000,000 bytes | `5000.0 MB` (there is no GB unit) |
| an empty folder | a single `total  0 B` row, padded |

```
a        1 B
total        1 B
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

