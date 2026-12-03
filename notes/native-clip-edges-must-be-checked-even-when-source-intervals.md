---
title: Native clip edges must be checked even when source intervals never overlap
tags: video, qa, footage, continuity
project: all-tron
agent: codex
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

What: Non-overlapping source time ranges do not prove a no-repeat edit when source files are edited reels containing replays or adjacent shots.
Why: Broad 0.5–1-second survey frames can miss a short hard-cut sliver at a selected window's first or last frame.
Use when: Producing footage-led explainers, especially from event replays, on-site screen recordings, or multi-shot development reels.
Pattern: Inspect actual conformed first/middle/last frames, then dense native edge timestamps; exclude adjacent shots and retime only neighboring picture boundaries, never approved speech. Preserve rejected revisions.
Evidence: All Tron AL-0009 native QC caught flame-test slivers in S07/S24, earlier gas-bench tail in S18, gauge head in S19, and daytime ramp head in S38 despite zero numeric interval overlaps; versioned trims remove them. Evidence in production/AL-0009-tesla-roadster/qa/source-edges and qa/editorial-critique-v1.md.
