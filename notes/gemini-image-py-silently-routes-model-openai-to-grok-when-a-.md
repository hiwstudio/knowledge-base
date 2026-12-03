---
title: gemini_image.py silently routes --model openai/* to Grok when a Grok token exists - point GROK_AUTH_JSON at a missing file to force the named model
tags: image-generation, gpt-image, openrouter, grok, backends, gotcha
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: C:\Users\ALLTRON\gemini_image.py tries Grok first for any request without --ref, and _blobs_grok replaces a non-grok model name with XAI_MODEL. So `--model openai/gpt-5.4-image-2` (or any google/ model) silently produces a GROK image whenever a valid token sits in ~/.grok/auth.json.
Why: the user asked for the ChatGPT image model by name (Mhidey Empire logos, 2026-09-10). Reading the code before running caught it; the output files would have looked fine.
Use when: a request names a specific non-Grok image model.
How: in the same PowerShell command set `$env:GROK_AUTH_JSON='C:\nonexistent\auth.json'` so _grok_token() returns None and the openrouter backend runs with the requested model. Latest OpenAI image model on OpenRouter on that date: openai/gpt-5.4-image-2 (no "2.5" exists there). It spelled MHIDEY / EMPIRE correctly in 8/8 logo images, 1024x1024.
