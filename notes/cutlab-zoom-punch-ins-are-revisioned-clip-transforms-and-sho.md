---
title: CutLab zoom punch-ins are revisioned clip transforms and should be checked with exact previews
tags: cutlab, zoom, edl, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-27
updated: 2026-09-27
---

What: CutLab footage punch-ins are native editable clip transforms; `set_transform` merges partial values and creates a revision when committed through `/api/v1/projects/{id}/apply`.
Why: A larger scale can be changed without recomposing, replacing media, or touching separate watermark and audio tracks. Exact `/preview` jobs show the actual output framing.
Use when: A user asks to adjust the intensity of an existing CutLab zoom treatment.
Evidence: Throughcut Tyson project proj_mjpq2djo revision 15 changed four footage clips from scale 1.05 to 1.12. EDL validation returned zero errors/warnings, and exact L1 previews at all four zoom moments were visually checked for face/headset framing.
