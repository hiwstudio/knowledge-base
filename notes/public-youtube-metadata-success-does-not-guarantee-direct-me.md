---
title: Public YouTube metadata success does not guarantee direct media downloads
tags: youtube, sourcing, 403, auth
project: channel
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: Public YouTube metadata lookup can succeed while direct media downloads return HTTP 403 and leave incomplete zero-byte partials.
Why: Metadata and media use separate delivery paths; a public video ID is not proof the media stream is anonymously retrievable.
Use when: Preparing a CutLab source manifest or diagnosing failed public-video imports; do not switch to browser-session credentials without explicit user authorization and policy approval.
Evidence: WAR RANKED pilot 001, five metadata matches but each media request returned 403; the cookie-based attempt was rejected and was not retried.
