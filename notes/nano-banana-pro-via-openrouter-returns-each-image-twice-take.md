---
title: Nano Banana Pro via OpenRouter returns each image twice, takes portrait from the prompt, and holds a script logo as wall signage
tags: image-generation, nano-banana-pro, gemini, openrouter, logo, branding, gotcha
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

﻿What: google/gemini-3-pro-image (Nano Banana Pro) through OpenRouter chat/completions, called via C:\Users\ALLTRON\gemini_image.py with one --ref, behaves like this (2026-09-11, Mhidey Empire studio concepts):
- Every call returns TWO images on the message. gemini_image.py saves both as image-N.png and image-N-2.png. They are the same picture (mean abs pixel diff 0.0 and 0.27), so -n 2 costs 2 calls and gives 2 real candidates plus 2 near-copies.
- Neither this model nor openai/gpt-5.4-image-2 lists image_config or aspect_ratio in supported_parameters (GET /api/v1/models/<id>/endpoints). Asking for "portrait orientation" in the prompt was enough for Nano Banana Pro: 848x1264 (2:3).
- With a solid-background logo image as --ref and a prompt asking for "dimensional wall installation ... reproduce letterforms exactly", it reproduced a handwritten script logo correctly as 3D wall signage in 2 of 2 images: right spelling, right connected strokes, secondary wordmark included.
Why: the duplicates double a review folder and look like variations when they aren't. Aspect control and logo fidelity are the two things you'd otherwise test first.
How to apply: expect and delete *-2.png duplicates (or check with a pixel diff) before presenting candidates. Request orientation in words and verify with PIL .size.
