---
title: Enhance a thumbnail by running the BASE frame through the image model and compositing text after, never the finished thumbnail
tags: thumbnail, image-generation, gpt-image, workflow, youtube
project: idea-lab
agent: claude-code
confidence: high
created: 2026-09-01
updated: 2026-09-01
---

Asked to "use the image model to enhance the thumbnail", the wrong move is to feed the
finished thumbnail in - image models garble baked-in typography and re-render arrows as
mush. thumbnail-lab already states the rule: keep text OUT of the generation pass.

WORKING ORDER:
  1. ffmpeg-extract and crop the base frame (no text, no graphics)
  2. img2img enhance THAT via gemini_image.py --ref (used openai/gpt-5.4-image-2):
     ask for grade/contrast/flare/vignette/sharpening and explicitly say
     "KEEP COMPOSITION AND FRAMING EXACTLY THE SAME" plus "do not add any text,
     letters, numbers, arrows or graphics"
  3. re-composite arrow + type in PIL (Impact, stroke_width=9 black) at coords
     re-measured against the ENHANCED frame

TRAPS MEASURED:
- openai/gpt-5.4-image-2 returns 1024x1024 SQUARE even when the reference image is 16:9.
  It does not follow reference aspect (unlike grok-imagine / hailuo-3, which do). Plan to
  crop back to 16:9 afterwards, and pick the crop so the subject keeps its position.
- The enhance pass RE-RENDERS anything you redacted. A licence plate blurred before the
  pass came back fully legible and had to be re-blurred after. Do privacy redaction LAST.
- Element coords shift after the pass - never reuse the pre-enhance arrow/text positions.

Legibility gate stays mandatory: downscale to 168x94 and actually look at it.
