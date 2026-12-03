---
title: Reference-video style transfer in HIW Studio means generalising stick-hiw style.json, not building a new system
tags: hiw, style, reference, video, idea-lab
project: idea-lab
agent: gemini
confidence: medium
created: 2026-10-24
updated: 2026-10-24
---

What: An owner request for a 'Style DNA' system (give a reference video, engine reproduces its style) mapped onto HIW Studio already-existing parts: stick-hiw/style.json is a hand-built style profile from the Mack reference, genPrompts.ts consumes it, and remotion-hub reference-kit extracts frame evidence.
Why: Avoid building a parallel platform or training a model; the gap is a styles/<name>/style.json registry plus a reference -> draft style -> 3 approved test stills step.
Use when: Anyone asks for reference-based style transfer, 'make it in this style', or a style library for the animation engine.
How: Only the image-generated path transfers by JSON; the Remotion puppet look is code. Keep look (style.json), motion (motion-library templates) and story (HIW_DIRECTOR) separate. Drop named characters/logos from extracted styles. Card: idea-lab/idea-bank/reference-style-transfer.md.
