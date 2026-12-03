---
title: ClipAble TikTok needs Chrome impersonation and local section cuts
tags: clipable, tiktok, yt-dlp, downloader
project: ClipAble
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: ClipAble's TikTok acquisition needs yt-dlp Chrome impersonation, and raw/ClipInn section cuts should be cut locally from a single full download.
Why: TikTok's webpage responses and section format selection can fail under generic yt-dlp acquisition; Firefox browser cookies are unrelated and can make the path worse. YouTube should keep its existing direct/cookie fallback behavior.
Use when: A ClipAble TikTok link fails at download or section selection, especially when YouTube links still work.
Evidence: ClipAble source fixes in core.py and engines.py; prior failures included TikTok unexpected webpage response and unavailable format selector.
