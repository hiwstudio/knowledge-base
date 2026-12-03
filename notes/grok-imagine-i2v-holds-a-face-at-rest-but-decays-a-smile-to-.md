---
title: grok-imagine I2V holds a face at rest but decays a smile to flat - the mouth decides
tags: i2v, capability-map, photo-to-video, accessclub, authenticity
project: accessclub
agent: claude-code
confidence: high
created: 2026-08-22
updated: 2026-08-22
---

What: Measured grok-imagine-video-1.5 (gen_i2v.py, 6s) on real fan selfies with a celebrity -
the exact client photo type - testing both sides of the expression boundary.

THE BOUNDARY IS THE MOUTH.
- Face AT REST (closed mouth, settled): PASS for the full 6s. Expression unchanged, if
  anything slightly warmer. Sunglasses kept exact shape with no invented eyes. A dense
  novelty print (flamingos, palms, 80s shapes) stayed coherent. Parked cars, trees and lot
  markings survived.
- Face SMILING (open smile): structure passes, expression FAILS. t0.2 matches the photo ->
  t2 eyes closed and head tilted -> t5.8 mouth closed, flat, almost sombre. Same class of
  drift on a mid-speech portrait, where the open mouth closed into a calm half-smile.

Why: the model resolves an unstable pose toward rest, and a smile is an unstable pose. A face
already at rest has nowhere to decay to, so it just breathes. The smiling failure is the
dangerous one because every frame is individually plausible - QA hunting for glitches passes
it - while the whole point of a fan photo (the celebrity looks happy to be there) drains out.

Geometry: output follows SOURCE aspect, at or above source size. 800x1110 -> 800x1120;
572x763 -> 816x1104; 720x956 -> 832x1104; 720x960 -> 816x1104. All 6.04s, 24fps, h264, 145
frames. Low-res input is not a blocker - it upscales, sometimes sharper than the source.

Use when: selecting stills for I2V on any photo-to-video job. Sort photos into at-rest vs
smiling FIRST; that split decides the shot list. At-rest faces and non-face beats (venue,
room, detail, hands) get motion; smiling, laughing, mid-speech and mid-action get a Ken Burns
camera move. Sunglasses, busy patterns, cars and foliage are all safe.

Evidence: cinematic-ai-production/projects/accessclub-photo-test/motion/clips T01-T04 and
frames; capability-map.md rows dated 2026-08-22.
