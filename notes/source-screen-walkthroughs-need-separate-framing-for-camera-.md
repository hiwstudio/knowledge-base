---
title: Source screen walkthroughs need separate framing for camera, inset and full-screen display phases
tags: throughcut, video, framing, ffmpeg, qa
project: throughcut
agent: codex
confidence: high
created: 2026-10-19
updated: 2026-10-19
---

What: Fravor JRE1361 switches between the speaker alone, speaker plus FLIR inset, and full-screen FLIR. One fixed speaker/inset crop chopped the full-screen sensor display and showed empty panels before the inset appeared.
Why: Layout changes are source content, not merely camera cuts. Inspect and map exact mode boundaries before framing; retain the complete actual sensor display and enough portrait height for leaning speakers. A project-specific chroma contrast detector helped locate transitions, but encoded boundary images remain the check.
QA: Preserve freeze-detector state with -reinit_filter0. Pair start/end events sequentially, never zip separate arrays after resets. Two FLIR holds were verified against every native30fps source frame inside the hold, excluding two edge frames; do not exempt arbitrary freezes just because a source exists. Intentional final stills may end at EOF.
Evidence: channel/channels/throughcut/content/production/jre-1361-fravor-tic-tac-encounter/production/sensor-source-phases.json, qa/scan-interpretation.json native_source_hold_verified and encoded contact pages. No generated/enhanced instrument pixels.
