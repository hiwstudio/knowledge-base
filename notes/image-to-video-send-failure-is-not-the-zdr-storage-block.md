---
title: image_to_video send failure is not the ZDR storage block
tags: grok, video, image-to-video, throughcut
project: throughcut
agent: Grok
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Built-in image_to_video can fail with "Video generation API request failed: error sending request for url (https://api.x.ai/v1/videos/generations)" before any clip is saved.
Why: That message is a request-send failure, distinct from the ZDR storage block that asks for output.upload_url or says video tools are unavailable under zero data retention.
Use when: A throughcut plate job says use only image_to_video, do not call REST, and stop on a ZDR or storage error.
Evidence: 2026-09-29 g01-webb.png, two identical send failures, no MP4 written. Privacy was already opt-out false and was not changed.
Workflow: One retry is enough for this send error. If it repeats, quote it and stop. Do not switch to the xAI REST API or regenerate the still.
