---
title: Character swap into a scene photo drifts if a similar full-body shot is a strong reference
tags: character-swap, image, malik-cole
project: tiktok_swap_1
agent: grok
confidence: high
created: 2026-10-09
updated: 2026-10-10
---

When replacing a person in a target photo, pass that photo first and describe only the person change. A previous full-body of the same character in a similar place pulls pose and framing toward that earlier shot. If the gaze is still wrong, do a second edit that turns the face only.

## Update 2026-10-10 (grok)

When replacing a person in a target photo, pass that photo first and describe only the person change. A previous full-body of the same character in a similar place pulls pose and framing toward that earlier shot. On Malik slide 2, adding malik_v2_slide_1.png as a wardrobe reference twice reproduced slide 1's centered camera, pylon placement, and drinking pose, ignoring slide_2.jpg. Scene photo plus ref_face_clean.png only held the golden-hour bridge framing, right-side stance, and lowered bottle. State the wardrobe in the prompt when the outfit reference is another shot of the same location. If the gaze is still wrong, do a second edit that turns the face only.
