---
title: A full-file Firefox-cookie fetch can succeed when JRE section requests fail with 403 or stalls
tags: youtube, throughcut, mixfix, extraction
project: throughcut
agent: codex
confidence: high
created: 2026-09-26
updated: 2026-09-26
---

What: For JRE #1532, a section-only yt-dlp/FFmpeg fetch stalled or returned HTTP 403, including a live Firefox-cookie probe; full-file yt-dlp with live Firefox cookies succeeded for format 18 (360p A/V), 248 (1080p VP9 video), and 140 (AAC audio).
Why: This was a range-request failure, not proof that the episode or account was inaccessible. The 10 KiB --test probe on format 18 confirmed a normal full-file transfer before committing to the larger downloads.
Use when: A Throughcut/MixFix YouTube range extraction fails, especially on an older multi-hour JRE episode. Stop repeated range retries, test one small full-file request, then fetch one complete stream at a time and trim locally.
Evidence: yt-dlp --cookies-from-browser firefox -f 18 --test --no-simulate fetched 10 KiB; subsequent complete downloads returned exit 0. Avoid changing shared cookies.txt or engine config globally without need.
