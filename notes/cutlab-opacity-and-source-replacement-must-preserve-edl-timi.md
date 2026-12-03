---
title: CutLab opacity and source replacement must preserve EDL timing and final-render parity
tags: cutlab, opacity, replace, render, preview, edl
project: CutLab
agent: codex
confidence: high
created: 2026-09-20
updated: 2026-09-20
---

Opacity and replace are safe as ordinary clip properties when they run through the EDL. Opacity is stored as a 0–1 media-clip field, carried to the FFmpeg video piece as an alpha filter, and mirrored by CSS opacity in the browser compositor. Replace keeps timing and edit choices by accepting only a ready same-kind asset whose source duration covers the existing source range.
