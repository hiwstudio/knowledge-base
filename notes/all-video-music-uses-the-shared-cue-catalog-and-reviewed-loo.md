---
title: All video music uses the shared cue catalog and reviewed loop metadata through assets music
tags: music, audio, workflow, alltronos, video
project: shared-audio
agent: codex
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

What: User wants a shared original instrumental library across all channels and engines, with clear scene roles, compatible companions and verified loops. Canonical files are assets/music/WORKFLOW.md, cues.json, library.json; root AGENTS.md, AlltronOS and Remotion hub route here.
Why: A generation prompt describes intent, not measured audio. Keep intended BPM/key separate, hide unreviewed imports, verify actual loop regions, and preserve meaningful source sound. Companion labels do not establish beat matching.
Use when: Any agent generates, imports, chooses or mixes video music. music.py now exposes cues/import-cue/plan/render-plan/mix; cue sheets reference existing Timing Map boundaries. Engines call this shared audio stage, not separate catalogs. Unattended legacy engines were not automatically rewired.
Evidence: 12 cue briefs, 11 passing tests including actual FFmpeg looping/silence/ducking and compatibility with fit; implementation-report.json. Fixed-gain loudness adjustment preserves auditioned loop seams. No original tracks generated yet.
