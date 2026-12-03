---
title: CutLab text layers reuse timed caption rendering on dedicated text tracks
tags: cutlab, text, titles, lower-third, captions
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab text layers can use the existing CaptionClip timing/render path while remaining distinct from generated captions by living on kind=text tracks named Text & titles. The composer should create a free text lane at the playhead, assign a stable clip ID, and select the new layer so Lens can edit its text, timing, and template. Title Card maps to ASS center alignment (5), while Lower Third maps to bottom-left alignment (1) with a boxed background; browser preview must mirror both placements.
