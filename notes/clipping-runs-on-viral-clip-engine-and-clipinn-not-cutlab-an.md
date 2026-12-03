---
title: Clipping runs on Viral Clip Engine and Clipinn, not CutLab - and Clipinn already implements sentence-snapped boundaries, a weighted rubric and a quality bar
tags: engines, clipping, viral-clip, clipinn, routing, shorts, scoping
project: idea-lab
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

﻿Corrected by the user 2026-08-10 after I mis-routed a research verdict to CutLab.

The clipping engines actually in production are:

- **Viral Clip Engine** (content/creathor/viral-clip-engine) - full local pipeline. ffmpeg extract,
  faster-whisper transcribe, moment selection, renders 9:16 in blur|center|split|face with burned
  subtitles plus a hook overlay. Local dashboard. Deliverables versioned as "Cut reframe vN".
- **Clipinn** (content/creathor/clipinn) - the inverted, bandwidth-cheap one. Analyse captions only,
  score candidates on a numeric rubric, download ONLY the selected segments, whisper each, render.
  SQLite (pipeline-state schema), every stage idempotent.

**CutLab (content/CutLab) is NOT finished.** It could become a production engine for clipping later,
but it is not the engine today. Do not route clipping/shorts work to it.

Why this keeps getting mis-routed: idea-lab/projects.md listed CutLab as "Clip cutting and
reframing" and did not list Viral Clip Engine's path or Clipinn at all, so an agent reading the
routing table in one gulp picks the wrong one. Fixed in projects.md the same day - both engines now
listed with paths and marked IN PRODUCTION, CutLab marked NOT FINISHED.

What Clipinn already implements, which matters when scoping any shorts-quality work (verified by
reading the source, not the README alone):
  - Clip boundaries snap to SENTENCE ends, never segment ends - a clip cannot open mid-sentence.
  - RUBRIC_WEIGHTS = hook 3.0, self_containment 3.0, payoff 2.0, emotion 1.5, quotability 1.0,
    density 1.0, duration_fit 1.0. Quality bar CLIP_QUALITY_BAR default 6.5, hard disqualifiers,
    non-max suppression on overlaps.
  - CLIP_MIN_SECONDS / CLIP_MAX_SECONDS default 15/58.
  - Adaptive visual pass: candidates flagged needs_visual get a 360p sample plus extracted frames
    and a vision review. Text-only candidates never touch it.
  - STYLE = blur | center | split | face, 1080x1920. BLUR_VIDEO_PCT default 0.5 means the video
    fills only half the frame height - that is a letterbox, and it is the crop that loses in the
    outdoor-Shorts measurement (see the outdoor-camping-shorts clip-race note).
  - Operator Mode is the default under Claude Code: the run pauses, writes select_task.json, the
    agent writes moments.json. Zero engine LLM calls.

Consequence for scoping: a "we need a shorts quality gate / hook rule / frame-0 check" request is
mostly RECONFIGURATION of Clipinn, not a build. Read the engine before writing a production spec.
