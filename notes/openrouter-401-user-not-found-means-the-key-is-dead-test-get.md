---
title: OpenRouter 401 User not found means the key is dead - test GET /api/v1/key before retrying; OPENROUTER_VIDEO_API_KEY still worked on 2026-09-10
tags: openrouter, api, keys, 401, debugging, machine
project: machine
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: on 2026-09-10 OPENROUTER_API_KEY in ~/.env returned HTTP 401 {"message":"User not found"} for every image call. OPENROUTER_VIDEO_API_KEY in the same file was valid (GET /api/v1/key -> 200, no limit).
Why: "User not found" reads like a bad model or account setting; it is a dead/revoked key. Four background generations failed before the key was checked.
Use when: any OpenRouter call returns 401.
How: check the key for free first, without printing it: Invoke-RestMethod https://openrouter.ai/api/v1/key -Headers @{Authorization="Bearer $k"}. For gemini_image.py, load the working key into $env:OPENROUTER_API_KEY in the same command (the script only imports alltron_env when that variable is empty). Tell the user the main key needs replacing.
