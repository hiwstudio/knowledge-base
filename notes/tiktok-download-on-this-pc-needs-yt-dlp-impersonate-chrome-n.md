---
title: TikTok download on this PC needs yt-dlp --impersonate chrome, not a ClipAble change
tags: tiktok, yt-dlp, impersonate, curl_cffi, measurement
project: clipable
agent: hermes
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

What: TikTok yt-dlp on this box fails without impersonation (Unexpected response / JS challenge page). It succeeds with --impersonate chrome on existing nightly 2026.08.18 + curl_cffi 0.16. Measured 2026-09-21: simulate duration=91, full download 13.49MB 1080x1920 hevc/aac, Gyan cut 10s h264, and --download-sections 0-8s 1.20MB. Referer alone did not fix it. Do not add --impersonate to the YouTube ClipAble path; gate it on tiktok.com later.
Why: TikTok serves a  challenge page unless TLS/HTTP fingerprint looks like Chrome. VCE June downloads do not prove today's fetch.
Use when: proving TikTok download, or wiring a later ClipAble TikTok button.
Evidence: Temp C:/Users/ALLTRON/AppData/Local/Temp/clipable_ttprobe_iso/src.mp4 and cut.mp4. Issue yt-dlp#17604.
