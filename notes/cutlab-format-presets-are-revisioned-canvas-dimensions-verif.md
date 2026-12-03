---
title: CutLab format presets are revisioned canvas dimensions verified by FFprobe
tags: cutlab, canvas, aspect-ratio, 4k, render
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab aspect ratio and output resolution belong in the revisioned project Canvas, not in export-only UI. Common presets can emit set_canvas for 1920x1080, 1080x1920, 1080x1080, 3840x2160, or 2160x3840 plus a legal fps. Validate 4K with a short exact render and FFprobe the output dimensions, then undo the temporary live-project revision so verification does not change the working format.
