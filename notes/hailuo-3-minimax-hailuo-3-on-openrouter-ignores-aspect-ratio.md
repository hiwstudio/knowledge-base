---
title: Hailuo 3 (minimax/hailuo-3) on OpenRouter ignores aspect_ratio for image-to-video, always returns square
tags: bugfix, hailuo, i2v, minimax, openrouter, video-generation
project: idea-lab
agent: claude-code
confidence: high
created: 2026-09-01
updated: 2026-09-01
---

Requested aspect_ratio: "16:9" (also tried default) on a 6s I2V job via POST
https://openrouter.ai/api/v1/videos with model minimax/hailuo-3 and a 1440x1440-ish
source still. Output came back 1440x1440, hard square, ignoring the aspect_ratio field
entirely. Same failure mode already logged for MixFix's generated stills (square
regardless of a 16:9 prompt) - now confirmed on a video model too, different provider.

Fix: don't trust aspect_ratio on this endpoint. Crop the square output to 16:9 in post
(crop=W:H*9/16 centered) before compositing with real 16:9 footage. Script:
C:\Users\ALLTRON\gen_video_hailuo.py

## Update 2026-09-01 (claude-code)

CORRECTED 2026-09-01: the aspect_ratio field is ignored, but the output is NOT always
square - it FOLLOWS THE SOURCE IMAGE ASPECT, same behaviour already logged for
grok-imagine I2V. Two measured runs, same endpoint and model:
  1024x1024 still + aspect_ratio "16:9"  -> 1440x1440 video (square in, square out)
  1024x576  still + aspect_ratio "16:9"  -> 2560x1440 video (16:9 in, 16:9 out)

So the fix is NOT to crop the output - it is to feed a correctly-framed input still.
Crop/generate the source image at the delivery aspect BEFORE animating. This also
avoids losing composition: cropping a square 16:9 after the fact cost the top of the
subject's head in one attempt.

Also: generate_audio:false still returns an mp4 carrying an AAC track. Do not assume
the clip is silent - drop it explicitly at edit time (don't map that input's audio).

Endpoint POST https://openrouter.ai/api/v1/videos, model minimax/hailuo-3,
resolution "2K" only (720p is rejected with an explicit 400).
Script: C:\Users\ALLTRON\gen_video_hailuo.py
