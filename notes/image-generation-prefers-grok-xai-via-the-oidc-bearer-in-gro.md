---
title: Image generation prefers Grok/xAI via the OIDC bearer in ~/.grok/auth.json - gemini_image.py orders grok then gemini then openrouter
tags: image-generation, grok, xai, openrouter, gemini, backends, mixfix
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-30
updated: 2026-08-30
---

Correction to the 2026-08-29 note that added an OpenRouter backend. The operator's
standing preference is the machine's OWN Grok/xAI account, not a second provider. Updated
2026-08-30 so C:\Users\ALLTRON\gemini_image.py tries backends in this order:

    grok (xAI)  ->  gemini  ->  openrouter

XAI IMAGE API (the "use Grok" path — the CLI itself has NO image command; it is a coding
agent). Auth is the OIDC bearer the CLI caches, same pattern as the i2v video note:
  token:    the single value's "key" in ~/.grok/auth.json (skip if expires_at has passed)
  list:     GET  https://api.x.ai/v1/image-generation-models
  generate: POST https://api.x.ai/v1/images/generations
            {"model": "...", "prompt": "...", "n": 1}   Bearer <token>
  models for this team (915e8d33): grok-imagine-image, grok-imagine-image-2.0,
            grok-imagine-image-quality   (grok-2-image does NOT exist here -> 404)
  response: data[].url (a temporary https://imgen.x.ai/... link) — NOT inline bytes.
            Fetch the URL to raw bytes. Some responses give b64_json instead; handle both.

WHY grok is skipped sometimes: xAI /images/generations is TEXT-TO-IMAGE only. A request
carrying reference images (--ref, the master-image consistency workflow) needs a
ref-capable backend, so `_backends(has_refs=True)` drops grok and goes gemini/openrouter.
Plain cutaway generation (MixFix, no refs) uses grok.

FALLBACK is now real: each backend's blob function raises BackendError instead of
sys.exit, and generate() tries the next backend on failure. An expired Grok token (they
last ~6h) degrades to gemini/openrouter automatically instead of failing the run. Only if
ALL configured backends fail does the tool exit.

MIXFIX needs NO change: assembly's generate.ensure_images() already shells out to
gemini_image.py via config generate.image_tool; making grok preferred inside the tool
means the engine now generates cutaways on the Grok account for free.

GOTCHAS unchanged: output is 1024x1024 SQUARE regardless of a 16:9 prompt (montage builder
fits to frame, fine there; raw stills must crop). Always prompt "no text, no watermark".
Verified 2026-08-30: grok-imagine-image-2.0 produced a filmic 1.6MB still, better texture
than the Gemini equivalent.
