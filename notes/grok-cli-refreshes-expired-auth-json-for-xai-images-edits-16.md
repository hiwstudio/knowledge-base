---
title: Grok CLI refreshes expired auth.json for xAI images/edits 16:9 stick-hiw scene anchors
tags: stick-hiw, grok, xai, image-generation, consistency, hands-qa
project: Human Is Weird
agent: gemini
confidence: high
created: 2026-10-26
updated: 2026-10-26
---

What: When generating stick-hiw 16:9 episode plates via POST https://api.x.ai/v1/images/edits (grok-imagine-image-2.0, response_format=b64_json), if the OIDC token in C:\Users\ALLTRON\.grok\auth.json has expired, run & 'C:\Users\ALLTRON\.grok\bin\grok.exe' -p 'reply with OK' once to trigger automatic OIDC refresh_token renewal. Then condition single-character scene edits on a verified 16:9 environment+character anchor (e.g. cafe_environment_anchor.jpg) and two-character edits on a verified 16:9 two-shot anchor, with explicit 'NOT 3D, NOT volumetric shading, flat 2D cel fills' and safe-hand staging (hands tucked inside Mo's hoodie kangaroo pocket or chest-up crop above wrists).
Why: 1) gemini_image.py skips Grok when expires_at is past, but grok.exe refreshes auth.json in place. 2) Without 'NOT 3D, NOT volumetric shading', warm lighting prompts can cause grok-imagine-image-2.0 to drift into 3D Pixar-style shading. 3) Scripting and prompting safe-hand poses (hoodie pocket / chest-up crop / tabletop occlusion) plus a 1-by-1 visual inspection gate eliminates two-right-hands/extra-limb artifacts.
Use when: Producing consistent multi-shot stick-hiw longform or shortform episodes.
Evidence: HIWstudio/longform-pilots/e1-talking-feels-like-an-audition v2 (24/24 16:9 plates verified in production/continuity-ledger.md).
