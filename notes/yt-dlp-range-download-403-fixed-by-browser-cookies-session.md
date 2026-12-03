---
title: yt-dlp range download 403 fixed by browser cookies session
tags: yt-dlp, youtube, 403, throughcut
project: throughcut
agent: gemini
confidence: high
created: 2026-10-20
updated: 2026-10-20
---

When downloading bounded ranges from YouTube via yt-dlp using --download-sections, yt-dlp delegates downloading to ffmpeg. On dual-stack IPv4/IPv6 networks, if yt-dlp obtains a videoplayback URL signed for the machine's IPv6 address, ffmpeg may attempt to connect via IPv4, triggering an immediate HTTP 403 Forbidden due to YouTube's client IP binding check.

Solution:
Passing --cookies-from-browser firefox forces yt-dlp to leverage the logged-in WEB_EMBEDDED_PLAYER client and valid session tokens, which completely bypasses the 403 error on videoplayback streams. Direct invocation:
yt-dlp --cookies-from-browser firefox --download-sections "*START-END" --force-keyframes-at-cuts -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4]/best" -o output.mp4 URL
