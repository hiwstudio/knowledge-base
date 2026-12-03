---
title: WAW dual-video split: Gyan vstack two windows of the same source; bottom is -an. Clipinn split only takes a still.
tags: clipinn, split, ffmpeg, warriors-at-war
project: warriors-at-war
agent: hermes
confidence: high
created: 2026-08-29
updated: 2026-08-29
---

What: Clipinn --style split only accepts a still (--split-image). When the operator wants a second playing clip on the bottom, cut both windows with Gyan ffmpeg, vstack 1080x960+1080x960, map audio from the top only (-an on the bottom input). Overlay at y=960 (middle seam).
Why: User asked top 0-17 + bottom 1:32-17s muted from the same UFC interview. Building a second clipinn style would be rebuilding the engine.
Use when: WAW split with two video panes from one source.
Evidence: bilal-hasan-shanghai-crj8 Crj8mN8iZ3I 2026-08-29; 17s 1080x1920 one audio stream.
