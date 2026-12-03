---
title: HIW reused alpha graphics need exclusive shot-end gating before the next character face
tags: hiw, flow, ffmpeg, alpha, continuity, qc
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: Reusing HIW alpha graphics over animated character clips carried a diagram into the first question frame488 and obscured Theo's face for one frame.
Why: Continuous source graphics outlived the exclusive shot boundary; dense boundary sheets caught the carryover.
Use when: Reusing graphics over changed footage; gate the overlay to explicit exclusive shot ranges and inspect the first face frame after each graphic insert.
Fix: Revision r02 uses FFmpeg overlay enable lt(n,488); baseline and failed r01 retained.
Evidence: HIWstudio/longform-pilots/c2-native-character-pro-x2/story-pilot-flow-video-r01/review-r01/writers-question-r02-boundary.png and full-story-provisional-r02-render.json. 615frames/20.5sec, decode/no-black pass, -14.05LUFS/-1.10dBTP.
