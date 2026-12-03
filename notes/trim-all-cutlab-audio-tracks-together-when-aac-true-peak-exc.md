---
title: Trim all CutLab audio tracks together when AAC true peak exceeds 0 dBFS
tags: cutlab, audio, ebu, true-peak, throughcut
project: Throughcut
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: A CutLab AAC export can exceed 0 dBFS true peak even when source dialogue and low music cues sound controlled; applying the same small trim to every audio track preserves their balance.
Why: Track-level gain lowers voice and music together, unlike lowering only the score, and leaves the per-cue arrangement editable.
Use when: An EBU R128 scan of an exported review draft reports a positive true peak.
Evidence: Revision 17 measured -12.5 LUFS / +0.7 dBFS; -2 dB on dialogue and all four music tracks produced revision 18 at -14.4 LUFS / -1.2 dBFS.
