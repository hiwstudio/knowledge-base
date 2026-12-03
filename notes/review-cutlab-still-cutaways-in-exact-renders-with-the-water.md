---
title: Review CutLab still cutaways in exact renders with the watermark layer above them
tags: throughcut, cutlab, stills, watermark, qc
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Throughcut's static CutLab cutaways are easiest to review as exact short renders from the live EDL, with the watermark layer left above them.
Why: Source-image inspection alone misses crop, fit, track ordering, opacity, and the compositor's actual result; midpoint previews show the real picture without depending on an unrendered UI playhead.
Use when: Adding still cutaways to a Throughcut CutLab draft; render a short window inside each hold, inspect every frame, and rerender any replacement at its new revision.
Evidence: Tyson #1904 revision 15 rendered and visually checked all seven cutaways; revised black-hole still was checked again at revision 17, and EDL validation confirmed seven six-second image clips under the watermark.
