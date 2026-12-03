---
title: Selected YouTube range recovery can switch formats while preserving verified chunks
tags: throughcut, youtube, download, ffmpeg, recovery
project: Throughcut
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: Bounded YouTube DASH downloads can recover a selected range by switching from a failing 1080p format to a freshly authenticated 720p format, retaining verified completed chunks.
Why: A format-specific CDN403 is not proof every format or selected-range method is broken. Refresh metadata/authentication and validate both audio and picture duration before reusing a chunk.
Use when: HLS is unavailable and a section download fails; never silently fall back to downloading the full episode. Record the lower source resolution and normalize mixed cached resolutions before assembly.
Evidence: Throughcut JRE1352 recovered all eight1178–1825s chunks using live Firefox cookies, web_embedded and298+140/136+140/18 after the1080p route403. Original1080p chunks retained. research/source-range-provenance.json records streams and sizes.
Limits: This is a tested recovery route, not a guarantee against future YouTube changes. Verify actual frame counts and source joins rather than trusting requested durations; keep dialogue as exact-sample PCM and encode the final continuous mix once.
