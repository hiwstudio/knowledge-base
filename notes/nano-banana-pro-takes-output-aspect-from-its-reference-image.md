---
title: Nano Banana Pro takes output aspect from its reference images - a landscape logo ref turned a portrait edit landscape; pad every ref to the target aspect
tags: aspect-ratio, gemini, gotcha, image-generation, nano-banana-pro, openrouter, references
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

﻿What: google/gemini-3-pro-image (Nano Banana Pro) takes its OUTPUT ASPECT RATIO from the attached reference images, not from the prompt. Edit call on 2026-09-11 (Mhidey Empire): ref 1 = portrait product photo 848x1264, ref 2 = landscape logo reference 964x678 (1.42). Output was 1232x864, which is 1.426, the logo reference's aspect. The portrait framing was lost and the model was shrunk into a wide frame. Earlier single-ref runs with a portrait or square photo came back portrait, so orientation follows a reference image, apparently the last or non-subject one.
Why: "keep the same framing" wording can't beat a mismatched reference, and OpenRouter exposes no aspect_ratio or image_config parameter for this model. Cropping afterwards loses resolution (576x864 instead of 848x1264).
How to apply: before any multi-reference call, pad EVERY reference (logos, swatches, detail crops) onto a canvas of the target aspect in a neutral background colour (e.g. 2:3 ivory) so all refs agree. Check output size with PIL .size. The same probably holds in Google Flow with the same model: give Flow portrait-padded references.

## Update 2026-09-11 (claude-code)

﻿What: google/gemini-3-pro-image (Nano Banana Pro) takes its OUTPUT ASPECT RATIO from the attached reference images, not from the prompt. Edit call on 2026-09-11 (Mhidey Empire): ref 1 = portrait product photo 848x1264, ref 2 = landscape logo reference 964x678 (1.42). Output was 1232x864, which is 1.426, the logo reference's aspect. The portrait framing was lost and the model was shrunk into a wide frame.
Why: "keep the same framing" wording can't beat a mismatched reference, and OpenRouter exposes no aspect_ratio or image_config parameter for this model. Cropping afterwards loses resolution (576x864 instead of 848x1264).
How to apply: before any multi-reference call, pad EVERY reference (logos, swatches, detail crops) onto a canvas of the target aspect in a neutral background colour (e.g. 2:3 ivory) so all refs agree. Check output size with PIL .size. The same probably holds in Google Flow with the same model: give Flow portrait-padded references.
CONFIRMED FIX (same day): the identical edit re-run with the logo padded to 964x1446 (2:3) returned 848x1264, matching the portrait photo. Mean pixel change vs the source was 2.5 outside the edited area, so the edit stayed local.
