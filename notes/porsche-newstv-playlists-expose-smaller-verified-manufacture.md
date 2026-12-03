---
title: Porsche NewsTV playlists expose smaller verified manufacturer footage files
tags: all-tron, porsche, sourcing, video
project: all-tron
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: Porsche NewsTV public embed pages expose a base64 var playlist containing explicit CDN variants, including smaller 1080p MP4s.
Why: The press-kit download button can point to a 3.7–5 GB original even though the same manufacturer reel has a roughly 273–300 MB 1920x1080 delivery file. Decode the published config instead of guessing filenames or downloading every original.
Use when: Sourcing authentic manufacturer footage for All Tron, before falling back to YouTube authentication or huge archive downloads.
Evidence: Public https://newstv.porsche.com/en/embed/305273.html supplies 1080p,720p,576p,288p,original and HLS entries. AL-0006 acquired 305273,305257,305256,305322 from explicit 1080p config URLs; publisher byte lengths, SHA-256, ffprobe dimensions and first/middle/end decode were checked. No browser cookies used.
Limits: Source windows still need native-card/empty-road/replay review. A downloadable 1080p reel is not proof of exact exposed internal hardware or raw microphone sound.
