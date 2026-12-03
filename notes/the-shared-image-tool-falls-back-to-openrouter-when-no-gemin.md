---
title: The shared image tool falls back to OpenRouter when no Gemini key is present - never report a capability missing from one call site
tags: image-generation, openrouter, gemini, mixfix, backends, method
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-29
updated: 2026-08-29
---

Found while wiring generated cutaways into MixFix `assembly` mode, 2026-08-29.

I told the operator "there is no API image generator wired, so mixed-type videos cannot
run unattended". That was wrong, and the way it was wrong is the reusable part: I checked
ONE call path (MixFix's generate.py, which emits FlowDeck jobs for hand-made images) and
reported a machine-wide capability gap from it. The machine had a shared generator all
along.

WHAT IS ACTUALLY THERE
  C:\Users\ALLTRON\gemini_image.py   the shared "prompt -> image file" tool
  ~/.env                             has OPENROUTER_API_KEY, NOT GEMINI_API_KEY

The tool was keyed to the direct Gemini API only, so it exited with "GEMINI_API_KEY not
set" and looked broken. It is not broken; its backend key had gone. Added a second
backend: direct Gemini still wins when its key exists (no existing caller changes),
otherwise the same prompt goes over OpenRouter chat/completions with
`modalities: ["image","text"]`. Images come back on `choices[0].message.images[]` as data
URIs, NOT as content parts the way Gemini returns `inlineData` — that difference is the
whole adapter.

11 image-output models are reachable on that key; `google/gemini-2.5-flash-image` is the
cheapest and was enough. Verified end to end: 6 images generated unattended, built into
montages, rendered into a finished 15.7-minute video, QA all-pass.

MIXFIX WIRING. `generate.ensure_images()` shells out to the tool (path in config
`generate.image_tool`, so the engine is not pinned to one machine) and files output where
`scene_images` already looks. It never raises: a missing tool, dead key or refusal falls
back to the pre-existing FlowDeck hand-off. Losing automation is acceptable, losing the
run is not. Coverage on the test video went 57.8% -> 75.3%, max gap 17.9s -> 6.5s.

GOTCHAS
- Images come back SQUARE (1024x1024) even when the prompt says 16:9 landscape. The
  montage builder fits them to frame, so it does not matter there, but anything using a
  raw generated still must crop or pad deliberately.
- Prompt every generated asset with "no text, no captions, no logos, no watermarks" or
  models add plausible-looking captions.
- The `image` visual_type is legacy in MixFix and never renders — only `generate` (a timed
  multi-image montage) reaches the screen. Planning a cutaway as `image` silently produces
  nothing.

THE RULE. Before reporting a capability unavailable, check the machine's global tools and
every backend they can reach, not just the call site in front of you. `where`, `~/.env`,
and a `kb find` would each have caught this in under a minute.
