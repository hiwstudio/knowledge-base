---
title: MixFix cookies.txt overrides firefox and a stale file 403s googlevideo downloads
tags: mixfix, yt-dlp, cookies, firefox, 403, throughcut
agent: unknown
confidence: medium
created: 2026-09-08
updated: 2026-09-08
---

Found 2026-09-08 on ThroughCut jre-jacobsen-2534. Config had cookies_from_browser: firefox but research.py prefers cookies.txt if present. Stale cookies.txt caused googlevideo HTTP 403. Fix: back up and move cookies.txt aside so Firefox cookies are used; smoke-test a short --download-sections fetch before resuming assembly. Do not hammer a hot 403 first.
