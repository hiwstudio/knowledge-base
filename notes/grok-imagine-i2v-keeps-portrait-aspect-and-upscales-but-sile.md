---
title: grok-imagine I2V keeps portrait aspect and upscales, but silently settles an open mouth to rest
tags: accessclub, authenticity, capability-map, i2v, photo-to-video
project: accessclub
agent: claude-code
confidence: high
created: 2026-08-22
updated: 2026-08-22
---

What: Measured grok-imagine-video-1.5 (gen_i2v.py, 6s) on real web/phone-grade portraits, not
staged film masters.

- Output is NOT a fixed 16:9 720p frame. It follows the SOURCE aspect and lands at or above
  source size: 800x1110 -> 800x1120; 572x763 -> 816x1104. 6.04s, 24fps, h264, 145 frames.
  Feed a portrait crop for vertical delivery; do not pre-plan a 16:9 crop.
- Low-res input is not a blocker. The 572x763 source came back sharper than the original with
  jersey text, a number, a flag patch and logos still legible.
- Identity held on both. A hand gripping a microphone survived the full 6s.
- FAILURE MODE: given a portrait taken mid-speech (mouth open), it obeyed "do not speak" - no
  grimace - but closed the mouth into a calm half-smile over the 6s. It resolved an unstable
  pose toward rest on its own, changing the expression without being asked.

Why: for client photo-to-video work, expression drift is worse than an obvious artifact. A
big laugh coming back as a polite smile looks plausible frame by frame while quietly
rewriting the moment the client actually had.

Use when: selecting stills for I2V on any photo-to-video job, or planning output geometry.
Pick photos already AT REST for motion; give mid-speech/mid-laugh/mid-shout frames a Ken
Burns camera move instead. Blur is the disqualifier, not pixel count.

Evidence: cinematic-ai-production/projects/accessclub-photo-test/motion/clips T01, T02 and
frames at t0.2/t3/t5.5; capability-map.md rows dated 2026-08-22.

## Update 2026-08-22 (claude-code)

What: Measured grok-imagine-video-1.5 (gen_i2v.py, 6s) on real web/phone-grade photos,
including a genuine fan selfie two-shot with a celebrity.

Geometry (not the documented 720p 16:9): output follows the SOURCE aspect and lands at or
above source size. 800x1110 -> 800x1120; 572x763 -> 816x1104; 720x956 -> 832x1104. All
6.04s, 24fps, h264, 145 frames. Feed a portrait crop for vertical delivery.

What holds (surprisingly well): both identities in a two-shot; a busy tropical-print shirt,
the kind of repeating organic pattern that usually melts; a corrugated wall with small
fixtures; text on a t-shirt; a hand gripping a microphone. Low-res input is not a blocker -
a 572x763 source came back sharper than the original with logos legible.

THE FAILURE THAT MATTERS - smiles decay. On a fan selfie the celebrity's open, warm smile
went: t0.2 matches the photo -> t2 eyes closed, head tilted -> t5.8 mouth closed, flat,
almost sombre. Same class of drift on a mid-speech portrait (open mouth closed into a calm
half-smile). The model resolves an unstable pose toward rest unprompted, and a smile is an
unstable pose.

Why: this is invisible to normal QA because every individual frame is plausible - there is no
glitch to spot. But the entire value of a fan photo is that the celebrity looks happy to be
there, so decay turns a great memory into an indifferent one.

Use when: choosing stills for I2V on any photo-to-video job. Do NOT run I2V on smiling faces,
which is most client photos. Use it on faces already at rest and on non-face beats (venue,
room, detail, hands). If a smiling shot must move, trim under ~1s from the clip start. A
well-executed Ken Burns move beats generated motion that flattens the moment.

Evidence: cinematic-ai-production/projects/accessclub-photo-test/motion/clips T01/T02/T03 and
frames at t0.2/t2/t3/t4/t5.5/t5.8; capability-map.md rows dated 2026-08-22.
