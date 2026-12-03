---
title: Never measure folder size with PowerShell EnumerateFiles AllDirectories: it follows pnpm symlinks and inflated .dsh 740x
tags: disk, powershell, symlinks, measurement, gotcha, windows
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-28
updated: 2026-11-28
---

What: On 2026-11-28, surveying C: (919.6 GB used, 32.9 GB free of 952) I measured
C:\Users\ALLTRON\.dsh at 209.09 GB / 28,518,548 files using

  foreach($f in (New-Object System.IO.DirectoryInfo($p)).EnumerateFiles('*','AllDirectories'))

The real size is 289 MB. Overstated by ~740x. The same walk took 1,634s and silently
stalled an earlier whole-drive scan for 27 minutes with zero output.

Why: .dsh\profiles\node_modules is a pnpm-style symlink farm (40 packages, every one a
reparse point with an empty LinkTarget in this listing). .NET's EnumerateFiles with
SearchOption.AllDirectories traverses directory reparse points, so the shared store gets
re-walked once per link, recursively. Both the byte total and the file count are
multiplied. The giveaway: an absurd file count next to a plausible byte count, and one
folder taking orders of magnitude longer than its neighbours.

Use when: measuring folder sizes on Windows, anywhere Node/pnpm/uv/cargo projects live.

  - Use Git Bash `du -sh <dir>` / `du -sh <dir>/*` — du does not follow symlinks.
  - If PowerShell is unavoidable, recurse manually and skip any dir whose
    Attributes has [System.IO.FileAttributes]::ReparsePoint.
  - Cross-check every headline size with a second method before reporting it. A single
    number from a single method is not a measurement.
  - Sanity-check against the drive total: child sizes summing above the volume's used
    bytes proves double-counting.
  - Treat "millions of files, few GB" (or a wildly slow single folder) as a link loop
    until disproven.
  - Write results incrementally per folder, never only at the end, or a stall is
    indistinguishable from a hang.
