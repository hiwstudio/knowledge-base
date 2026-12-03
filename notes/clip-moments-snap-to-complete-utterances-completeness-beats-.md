---
title: Clip moments snap to complete utterances; completeness beats exact duration
tags: viral-clip, clip-boundary, analyze, moments
project: viral-clip-engine
agent: grok
confidence: high
created: 2026-08-05
updated: 2026-08-05
---

What: Viral clip moment boundaries now snap to full transcript utterances (sentence/thought starts and ends), not only nearest word ?1s. SCAN/JUDGE prompts require standalone complete thoughts; JUDGE payload includes opening_line, closing_line, context_before/after. Duration is soft: CLIP_DURATION_GRACE (default 20s) past MAX may finish a thought; never hard-cut with end=start+MAX mid-sentence. Grow/shrink only by whole segments.

Why: User 2026-08-05 ? every clip must have a clean natural beginning and ending; prioritize complete coherent moments over target duration. Reinforces 2026-07-24 hard rule already in project memory.

Use when: changing clip selection, analyze.py snaps, CLIP_MIN/MAX/GRACE, or reseeding moments.json for clip mode.
