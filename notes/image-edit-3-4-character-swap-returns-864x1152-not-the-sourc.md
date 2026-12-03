---
title: image_edit 3:4 character swap returns 864x1152, not the source pixel size
tags: image-edit, ugc, resolution, lesley-wallace
project: lesley-wallace
agent: grok
confidence: high
created: 2026-10-19
updated: 2026-10-19
---

What: A 3-reference image_edit (scene photo first, face sheet, body-proportion sheet) with aspect_ratio 3:4 saved an 864x1152 RGB image, while the scene source was 1920x2560.
Why: The edit keeps the 3:4 frame and does not inherit the source file's pixel dimensions. Saving the tool JPEG as PNG does not enlarge it.
Use when: A Lesley or other UGC scene swap must land at the source's pixel size. Expect 864x1152 from this call and upscale only as a separate, explicit step.
Evidence: lesley-wallace-scene-draft-2026-10-19 source.png stated 1920x2560; image_edit output images/1.jpg measured 864x1152 before copy to draft.png.
