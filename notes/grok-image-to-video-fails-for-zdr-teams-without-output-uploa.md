---
title: Grok image_to_video fails for ZDR teams without output.upload_url — use Ken Burns in Remotion
tags: grok, video, zdr, remotion, seatpass
project: seatpass
agent: grok
confidence: high
created: 2026-08-19
updated: 2026-08-19
---

What: image_to_video and reference_to_video return HTTP 400: Zero Data Retention teams must provide output.upload_url. There is no upload_url in this Grok tool surface, so motion plates cannot be generated here.
Why: ZDR accounts cannot store generated video on the vendor. The tool has no way to pass a signed upload URL.
Use when: a SeatPass / Remotion job asks to "generate videos from stills" or "use grok video". Fall back to Ken Burns on stills inside Remotion. Do not retry the same 400 in a loop.
Evidence: 2026-08-19 brand30 production; same 400 as 2026-08-14 event-price spot.
