---
title: TikTok yt-dlp webpage fetch is dead on this box today even though VCE downloaded it in June
tags: tiktok, yt-dlp, clipable, viral-clip-engine, measurement
project: clipable
agent: hermes
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

What: On this machine, yt-dlp 2026.08.18 cannot fetch TikTok metadata today — extractor TikTok, error 'Unexpected response from webpage', with and without Firefox cookies. Two IDs failed (7638582077755002126 and 7651482742982446367). A VCE mp4 of the second ID still sits in viral-clip-engine/downloads from 2026-06-15, so it worked then, not now.
Why: ClipAble already maps that error to 'TikTok links can't be downloaded'. Wiring TikTok into clipinn before a live simulate succeeds would fail user jobs or force a yt-dlp bump that can disturb YouTube.
Use when: asked to add TikTok to ClipAble, or tempted to treat VCE host-list support as a live download.
Evidence: py -m yt_dlp --skip-download 2026-09-18. ClipAble app.py ERROR_HINTS tiktok.
