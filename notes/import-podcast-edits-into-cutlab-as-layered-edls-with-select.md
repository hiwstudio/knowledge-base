---
title: Import podcast edits into CutLab as layered EDLs with selected source handles
tags: cutlab, throughcut, edl, video
project: throughcut
agent: codex
confidence: high
created: 2026-09-26
updated: 2026-09-26
---

What: A Throughcut review cut can be loaded as a real CutLab project by importing selected source video and separate dialogue windows with two-second trim handles, then committing layered EDL ops through /api/v1/projects/{id}/apply.
Why: Importing only a final MP4 hides cuts and overlays; ingesting the full multi-hour source creates unnecessary proxy work. Separate assets preserve adjustable cuts, zoom transforms, dialogue, image inserts, labels, watermark, and scenes.
Use when: Moving a Remotion-enhanced long-form podcast cut into CutLab for editorial review.
Evidence: Throughcut Tyson #1532 CutLab project proj_mjpq2djo has 13 ready assets, seven tracks, 8:43.6 duration, EDL validation with zero errors or warnings, and two exact L1 previews visually checked. Import script and handoff README are in the Throughcut production cutlab-import folder.
