---
title: Night-out slide swaps no-op or moderate when the source photo leads
tags: image-edit, ugc, lesley-wallace, moderation
project: lesley-wallace
agent: grok
confidence: high
created: 2026-10-24
updated: 2026-10-24
---

What: Night-out source-slide JPGs at 3072x4096 are rejected by image_edit as too large. A 1152x1536 JPEG proxy is accepted. A 3-reference swap (scene, face-v1-candidate-b, body-proportions-v2) then returned the source woman unchanged. Reordering so the face portrait led either content-moderated (slide 1, imagine:content-moderated) or still kept hoop earrings and the source face (slides 3 and 5).
Why: The editor does not inherit a 3:4 source's pixel size, and these fashion frames are strong enough that the scene photo wins over the identity sheets. A moderation reject is a stop, not a cue to rephrase the same swap.
Use when: Editing 2026-10-20-night-out source-slide-1, 3, or 5 into Lesley. Downscale first. If the edit no-ops or returns content-moderated, do not save the result as lesley-slide-*.png and do not retry a paraphrased face swap.
Evidence: image_edit error "image reference is too large to process (3072x4096)"; later HTTP 400 imagine:content-moderated on the slide-1 edit; images/1.jpg through images/5.jpg inspected 2026-10-24.
