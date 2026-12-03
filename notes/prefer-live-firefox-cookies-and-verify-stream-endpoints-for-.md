---
title: Prefer live Firefox cookies and verify stream endpoints for MixFix range downloads
tags: mixfix, clipinn, youtube, segments
project: mixfix-engine
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: MixFix preferred an exported cookies.txt over Firefox. On 2026-09-28, the saved jar got a googlevideo video-stream 403 for JRE #1532 while the same 20-second 1080p section succeeded with live Firefox cookies.
Why: Exported sessions can age independently of the browser; yt-dlp can also exit 0 with a partial MP4, so a video-stream presence check alone is not enough.
Use when: Fetching long podcast sections. Prefer configured live Firefox, force H.264, use 45-second resumable range chunks with 12-second request spacing, and validate video duration plus audio endpoint before caching. Never fall back to the full upload silently.
Evidence: MixFix fetched a 60-second deep range as 2 chunks (60.060s video/60.053s audio, 15.95MB) and a 180-second deep range as 4 chunks (180.046s video/180.057s audio, 57.89MB); 127 focused tests passed. Code and runbook: C:\Users\ALLTRON\content\creathor\mixfix-engine\mixfix\research.py and lessons/live-browser-cookies-and-complete-section-probes.md.
