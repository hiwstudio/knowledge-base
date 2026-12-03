---
title: SeatPass TikTok Studio web upload currently presents a video-only form
tags: seatpass, tiktok, cdp, workflow
project: seatpass
agent: codex
confidence: medium
created: 2026-10-19
updated: 2026-10-19
---

What: The SeatPass TikTok Studio page in the shared Chrome profile presents a video-only upload form.
Why: The existing SeatPass image-post flow for Facebook/Instagram does not carry over to this TikTok Studio page; submitting a static PNG here is unsupported.
Use when: preparing static SeatPass graphics for TikTok through HermesSharedChrome. Verify another native photo-post route or prepare an approved video variant before promising publication.
Evidence: On 2026-10-19, CDP port 9222 opened https://www.tiktok.com/tiktokstudio/upload and the visible form read “Select video to upload”; no TikTok-specific uploader script was found in the documented workflow folders.
