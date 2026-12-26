TITLE: Print readable sizes, largest first

The report now prints readable sizes instead of raw byte counts, so large files are easy to spot.

- Sizes are shown in B, KB or MB (1 KB = 1000 B; MB is the largest unit)
- Files are listed largest first, not by name
- Columns are aligned, and a \`total\` line is added at the end

Output for \`python3 foldersize.py sample\`:

\`\`\`
video.bin      2.3 MB
access.log    48.2 KB
notes.txt       731 B
total          2.4 MB
\`\`\`

\`python3 -m unittest\` passes (1 test). It covers the unit formatting, not the ordering, alignment or total line.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
