---
title: Stick-hiw character lock uses xAI images/edits off the ref sheet plus full-bleed prompts
tags: stick-hiw, image-generation, consistency, grok
project: HIW
agent: hermes
confidence: high
created: 2026-09-18
updated: 2026-09-18
---

What: For stick-hiw stills, POST https://api.x.ai/v1/images/edits with grok-imagine-image-2.0, response_format=b64_json, and image.url as data:image/jpeg;base64 of characters/refs/<id>.jpg. Prompt: keep this exact character + full-bleed 16:9 + no caption gutter + no text.
Why: Text-to-image redesigns Mo every scene. Leaving "bottom third open" for captions makes empty bars. URL fetch 403s; b64_json works.
Use when: generating or regenerating stick-hiw scene PNGs.
Evidence: the-reality-of-cannabis v2 stills; hiw-mo-edit-test.png.
