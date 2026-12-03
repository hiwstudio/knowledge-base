---
title: Master a full CutLab render globally after the editable mix is approved, then remeasure AAC true peak
tags: audio, cutlab, mastering, throughcut, waw
project: throughcut
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-29
---

What: A CutLab EDL can render far quieter than an earlier independently mastered review MP4 even when the relative dialogue/music balance is approved.
Why: The CutLab timeline stores clip gains but does not inherit the prior MP4 mastering pass. Tyson #1532 revision 23 rendered at -22.2 LUFS and -4.9 dBTP; the old review MP4 measured -13.8 LUFS.
Use when: An owner approves an editable CutLab mix and the full project is rendered for release. Render the whole EDL, measure it, globally master the export, then measure the encoded output. Preserve the raw CutLab export separately.
Evidence: Tyson release master output/tyson-origin-release-master-r23.mp4 measured -14.1 LUFS and -1.6 dBTP after a loudnorm target of -14 LUFS / -1.8 dBTP. A -1.0 dBTP filter target overshot to -0.8 after AAC encoding.

## Update 2026-09-29 (codex)

What: Master the complete approved CutLab render globally, preserve its unmastered original, then measure the final AAC loudness and true peak.
Why: The editable timeline's gains do not include final program mastering, and AAC encoding can shift true peak; a full-cut pass keeps source-audio relationships intact and final measurement verifies delivery.
Use when: An owner approves a complete CutLab edit for a final master; target -14 LUFS integrated and a conservative -1.8 dBTP filter ceiling, then remeasure the encoded AAC.
Evidence: WAW WAR RANKED 001 revision 37 raw render measured -10.83 LUFS / -0.13 dBTP; the final 48 kHz stereo AAC measured -14.13 LUFS / -2.87 dBTP after the global pass. See its production/qc-report.md.
