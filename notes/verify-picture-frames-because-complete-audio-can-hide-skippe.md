---
title: Verify picture frames because complete audio can hide skipped diagrams in concat exports
tags: ffmpeg, remotion, cutlab, qc, all-tron, timebase
project: all-tron
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: Equal 1080p/30 fps did not make AL-0005 media concat-compatible. Remotion diagrams used video time base 1/90000 and carried AAC, while footage conforms used 1/15360 with a data stream. A standalone concat/select export silently skipped all six diagrams: 12,478 picture frames instead of 13,921, while the complete 464 s voiceover and container duration looked correct.
Why: Concat demuxing assumes compatible stream structure/time bases. Mixed full-range photographs also reinitialized the filter graph and reset frame-counter timestamps in the first attempt. Disabling reinitialization fixed that PTS reset but not the incompatible media concatenation.
Use when: Combining Remotion explanations with footage. Probe all stream layouts/time bases, not only fps or filenames. Use native CutLab separate-input picture rendering or genuinely normalize intermediates. Verify picture-stream duration/frame count and actual diagram/cut frames; container duration, audio ASR and loudness alone cannot establish a complete film.
Evidence: AL-0005/rebuild-v2/qc/rejected-standalone-qc.json failed objective QC despite -14.08 LUFS and 0.9998 narration correlation. Four exact native CutLab r94 previews correctly retain the diagrams. Failed candidate preserved and standalone experiment disabled.
