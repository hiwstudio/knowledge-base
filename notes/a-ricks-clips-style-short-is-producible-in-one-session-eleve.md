---
title: A Ricks-Clips-style Short is producible in one session: ElevenLabs timestamps as the clock, Canvas2D characters, three.js inked world
tags: remotion, three.js, shorts, elevenlabs, style-transfer, technique
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-11-29
updated: 2026-11-29
---

What: 65.5 s 1080x1920 Short ("Oregon's Plan to Blow Up a Whale") built end to end: script (paradox hook, "You see" pivot, ironic last line) -> ElevenLabs /with-timestamps (character alignment -> word times, no Whisper needed) -> Remotion + @remotion/three world keyed to word indices -> two-pass loudnorm master. Code: remotion-projects/motion-lab/src/whale/.
How: characters are Canvas2D drawings redrawn synchronously in the R3F render body only when their state JSON changes (no async delayRender needed, unlike SVG rasterising); camera = list of shots (word-timed, smootherstep travel, creep push-in, follow-an-object shots, flip-sign shakes); lighting = palette keys blended per beat; ink = back-face hull shader.
Gotchas: (1) a low-poly whale in grey reads as rocks - saturated blue, white belly, vertical flukes and an X eye fixed recognition; (2) vertical frames are ~0.41 x distance wide - signs/billboards need the camera far back or they crop; (3) ElevenLabs free tier refuses mp3_44100_192 with 403 - use mp3_44100_128; (4) ffmpeg loudnorm(linear) + AAC still overshot to -0.5 dBTP - add aformat=stereo, an oversampled alimiter (limit 0.78) after loudnorm; (5) a 1/3-scale muted draft (2.6 min) plus contact sheets is the cheap review loop before the 8-min full render.
Evidence: out/whale/whale-short-v1.mp4 - 1965 frames, -14.3 LUFS / -1.2 dBTP, zero black/freeze events; production/exploding-whale/qc-report.md.
