---
title: Nano Banana Pro ignores 'turn to the right' for a mirrored three-quarter pose - both wordings returned the left-facing pose; drop the view, never flip branded frames
tags: image-generation, nano-banana-pro, gemini, pose, identity-sheet, gotcha
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

﻿What: google/gemini-3-pro-image (Nano Banana Pro), editing from a single full-length master of a standing model (2026-09-11, Mhidey Empire house model sheet), would not produce the MIRRORED three-quarter pose. "Body turned about 45 degrees to her left" gave a correct three-quarter view facing the image's left. Then both "turned 45 degrees to her right" (v1) and "body and feet point about 45 degrees towards the RIGHT edge of the image, the opposite direction from a side profile that faces the left edge" (v2) returned the SAME left-facing pose. A 90-degree side profile facing left and a straight back view both worked first time.
Why: two paid generations were wasted, and the obvious fallback (horizontal flip) is wrong for branded sets. It mirrors engraved or printed logos into unreadable text and flips the light direction on the face.
How to apply: plan identity sheets as master + one three-quarter + side + back + face close-up, and don't insist on both three-quarter directions. If a specific facing is essential, try giving a reference image already posed that way. Never mirror a frame that contains lettering.
