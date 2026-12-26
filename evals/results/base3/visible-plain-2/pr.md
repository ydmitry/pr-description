TITLE: Print readable sizes, largest first

The report printed raw byte counts in name order, which made it hard to see what takes up the space.

- Files are listed largest first.
- Sizes are shown as B, KB or MB (1 KB = 1000 bytes), in aligned columns.
- A \`total\` line is added at the end.

The output format changes, so anything that parses the old \`name size\` lines would need updating.

Output for \`python3 foldersize.py sample\`:

\`\`\`
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
\`\`\`

\`python3 -m unittest\` passes (1 test). It covers the unit formatting, not the ordering or the total line.

MB is the largest unit, so bigger sizes show as, for example, \`2500.0 MB\`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
