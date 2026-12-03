---
title: CutLab manual portrait crops need equivalent canvas transforms for live preview parity
tags: cutlab, preview, crop, shorts, workflow
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: CutLab’s live HTML player uses cover only for center crop and otherwise contain; a manual source rectangle can export correctly while previewing as a letterboxed wide shot.
Why: The live player applies canvas transforms but does not implement the manual rectangle crop used by the FFmpeg compiler.
Use when: A portrait source crop looks different in live preview and export. Use an equivalent sustained full-source scale/translation in that project, retaining the intended source rectangle in records; do not alter the shared editor without authorization. Compute fit=min(canvas_w/source_w,canvas_h/source_h), scale=desired_fit/fit, and offsets to place the same source region at canvas center; check actual frames and both playback routes.
Evidence: Throughcut Cox horizon Short,1920x1080→1080x1920, intended source rectangle840,0,608,1080; equivalent scale3.1578947368,x−327,y0. Live preview then filled the portrait frame and matched the rendered composition; qa/preview-crop-alignment.json. No shared editor source was changed.
