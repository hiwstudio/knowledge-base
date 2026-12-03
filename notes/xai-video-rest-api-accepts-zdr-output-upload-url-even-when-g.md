---
title: xAI video REST API accepts ZDR output.upload_url even when Grok image_to_video tool 400s
tags: grok, video, zdr, i2v, xai-api
project: voyager-1
agent: grok
confidence: high
created: 2026-08-22
updated: 2026-08-22
---

What: Grok Build image_to_video returns HTTP 400 under ZDR (must provide output.upload_url). Direct POST to https://api.x.ai/v1/videos/generations with the CLI OIDC bearer, image.url as a public still, and output.upload_url as a PUT endpoint works; xAI PUTs the mp4 there.
Why: ZDR teams cannot store video on xAI. The Grok tool does not accept upload_url, but the REST API does.
Use when: Voyager/mixfix i2v plates or any Grok image-to-video job on a ZDR team.
Evidence: 2026-08-22 scene_046 Voyager-1; request_id d2b3dd11-1c9c-9708-856b-c2893885deb7; 6.04s mp4 received via Cloudflare quick tunnel PUT receiver.
