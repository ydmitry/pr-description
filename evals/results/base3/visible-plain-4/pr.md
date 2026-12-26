TITLE: Print readable sizes, largest first

The report now prints readable sizes, lists the largest files first, and ends with a total.

- Units are decimal (1 KB = 1000 B) and stop at MB, so larger files show as thousands of MB.
- Names are padded so the sizes line up.
- Adds a test for the size formatting. Sorting and the total have no test.

`python3 -m unittest` passes (1 test). Output of `python3 foldersize.py sample`:

```
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)
