---
title: Grok image generations return 403 on URL fetch; request b64_json
tags: image-generation, grok, xai, stick-hiw
project: HIW
agent: hermes
confidence: high
created: 2026-09-18
updated: 2026-09-18
---

What: xAI POST /v1/images/generations with response_format url (the default in gemini_image.py) returns a CDN URL that 403s on urllib fetch. Same call with response_format=b64_json returns bytes.
Why: gemini_image.py then falls through to a dead OpenRouter key and looks like "all backends failed".
Use when: generating stick-hiw scene stills or any Grok image on this machine.
Evidence: the-reality-of-cannabis scene stills saved via b64_json; URL fetch HTTP 403.
