---
title: Recalculate CutLab watermark offsets after resizing to preserve edge margins
tags: cutlab, qa, render, throughcut, watermark
project: Throughcut
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

CutLab Transform x/y are offsets from the centered media fit, not absolute top-left pixel coordinates. For the 620×150 Throughcut wordmark on a 1920×1080 canvas at scale 0.265625, it renders at 510×124. The old lower-left offset (-769,481) clips the enlarged mark; (-655,438) places it at 50 px from the left and 40 px from the bottom. Verify this from the exact render because logo scale changes alter the visible bounds.

## Update 2026-09-30 (codex)

What: CutLab transform x/y are offsets from the centered media fit, not absolute top-left pixel coordinates.
Why: The 620x150 logo at scale 0.265625 renders as 510x124 on 1920x1080; the old (-769,481) offset clipped it after the 1.7x size increase.
Use when: Resize a watermark or other transformed image and recalculate safe margins from the rendered dimensions.
Evidence: The exact preview showed (-655,438) placed the full logo at 50 px left and 40 px bottom; verify each new size in a render.
