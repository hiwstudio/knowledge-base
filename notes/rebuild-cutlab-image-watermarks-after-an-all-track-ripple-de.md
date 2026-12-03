---
title: Rebuild CutLab image watermarks after an all-track ripple delete
tags: cutlab, edl, watermark, timing
project: Throughcut
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

What: An all-track ripple delete cannot split an image watermark because CutLab requires image clips to keep source in_ms at zero.
Why: The ripple helper advances in_ms on both halves of any clip spanning the removed range; image-clip validation rejects the resulting nonzero source offset.
Use when: Before removing a teaser from a timeline that has a full-length image watermark, remove that watermark clip, ripple-delete all tracks so scene markers shift, then re-add the watermark at timeline zero with in_ms zero and the new duration.
Evidence: Throughcut JRE #1041 revision 43 removed 16,961 ms this way; the picture and dialogue both start at source offset 16,961 ms, and the timeline validates at 618,801 ms.
