---
title: Grok image_gen 16:9 masters come out at 1280x720
tags: grok, image-gen, ugc
project: UGC
agent: grok
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: image_gen with aspect_ratio 16:9 writes a 1280x720 RGB JPEG under the session images folder. There is no resolution parameter.
Why: the tool only accepts prompt and aspect_ratio. Saving as PNG does not add pixels; a real upscale would be a separate step.
Use when: a UGC master or inbox file is specified as high-resolution PNG and the source is image_gen.
Evidence: malik-cole req-0005 candidate-1, PIL size (1280, 720) from images/1.jpg.
