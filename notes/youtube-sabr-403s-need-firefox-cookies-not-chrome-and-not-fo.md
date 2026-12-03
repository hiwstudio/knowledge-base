---
title: YouTube SABR 403s need Firefox cookies not Chrome and not forced android clients
tags: youtube, yt-dlp, clipping, viral-clip, warriors-at-war
project: channel
agent: grok
confidence: high
created: 2026-08-18
updated: 2026-08-18
---

What: YouTube full-file downloads 403 on SABR/HLS unless you use Firefox cookies. Chrome/Edge cookie DBs are locked while those browsers run (yt-dlp #7271).
Why: 2026 SABR experiment skips anonymous android/ios HTTPS formats. Forcing those clients plus missing_pot admits broken streams. Firefox cookies + a simple b[height<=720] progressive format (18) succeeded on qOFdcWr-uRA after anonymous and Chrome-cookie attempts failed.
Use when: Viral Clip Engine or Clipinn cannot download a YouTube URL (403 / SABR / cookie DB copy error).
Evidence: 2026-08-18 WAW UFC 331 presser. Nightly yt-dlp 2026.08.18 still 403'd HLS fragments without cookies. Firefox extracted 856 cookies and pulled 78.4 MB format 18 in ~4 min.
