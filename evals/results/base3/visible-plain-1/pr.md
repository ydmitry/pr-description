TITLE: Print readable sizes, largest first

`foldersize.py` output is now easier to scan:

- Sizes are shown as B, KB or MB (1 KB = 1000 B; MB is the largest unit) instead of raw byte counts.
- Files are listed largest first instead of by name.
- Columns are aligned, and a `total` line is added at the end.

Anything that parses the old `name bytes` output will need updating.

Testing: `python3 -m unittest` passes (1 test, covering unit formatting). Running on `sample/` prints:

```
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)
