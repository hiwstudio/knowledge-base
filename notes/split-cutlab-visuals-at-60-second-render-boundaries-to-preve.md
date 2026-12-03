---
title: Split CutLab visuals at 60-second render boundaries to prevent entrance fades from restarting mid-shot
tags: cutlab, render, fade, throughcut, qa
project: Throughcut
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

What: CutLab divides full renders into 60-second chunks, and a visual clip crossing a boundary can have its fade-in applied again at the start of the next chunk.
Why: The continuation is rendered as a fresh segment, so restarting the entrance fade briefly darkens a mid-shot overlay.
Use when: A review render shows a dark pulse at a 60-second mark while a cutaway continues across it; split the EDL clip at the boundary, keep the entrance fade only on the first piece, and the exit fade only on the last piece.
Evidence: Throughcut JRE #1041 r41 showed the phone cutaway dark at 240s; r42 split the four crossing clips, and sampled frames at 60, 240, 300, and 360s stayed continuous.
