---
title: Import HIW Shorts into CutLab as scene clips and aligned narration slices
tags: hiw, cutlab, edl, video
project: HIWstudio
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: An image-based HIW Short can be handed to CutLab as ten individually encoded scene clips plus one normalized narration WAV, split into aligned audio clips and explicit story scenes in a fresh project.
Why: A final MP4 hides shot-level replace/trim and voice timing; scene-level video/audio tracks preserve the reviewed cut while making owner revisions direct.
Use when: Delivering a stick-hiw Short for CutLab preview after VO-first retime and still-image assembly.
Evidence: HIWstudio stick-hiw/projects/tomorrow-me-v2/production/import_cutlab.py created CutLab proj_hkz2hzle rev 12; EDL validated with zero errors/warnings, exact L1 opening/payoff previews rendered with both streams. Source 21.4667 s; CutLab 21.435 s due per-clip millisecond rounding in final hold.
