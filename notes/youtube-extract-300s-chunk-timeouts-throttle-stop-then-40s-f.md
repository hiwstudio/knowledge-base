---
title: YouTube extract: 300s chunk timeouts = throttle; stop then 40s Firefox probe before resume
tags: youtube, throttle, extract, mixfix
project: throughcut
agent: unknown
confidence: medium
created: 2026-09-24
updated: 2026-09-24
---

MrBallen jre-mrballen-2543 run_25f2518a6c failed 2026-09-22: chunk 1/11 of fddF7pRu9Fs timed out 4x at 300s; no archive. After cooldown, bare 40s yt-dlp --cookies-from-browser firefox --download-sections around window start landed ~1.2MB in ~78s on 2026-09-24; then resume assembly. Do not hammer retries. One heavy YouTube job on GREATNESS at a time (ClipInn can block).
