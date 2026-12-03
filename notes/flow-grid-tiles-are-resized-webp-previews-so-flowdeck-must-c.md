---
title: Flow grid tiles are resized webp previews, so FlowDeck must capture the =s0 original URL
tags: flowdeck, google-flow, capture, resolution, image-generation
project: HIWstudio
agent: claude-code
confidence: high
created: 2026-11-24
updated: 2026-11-24
---

What: Flow tile <img> URLs are flow.google.com/asb/<id>=s<N>-rw. Portrait tiles use =s512-rw, which is a 286x512 webp. Landscape tiles use =s1600-rw, full size but re-encoded as webp. Flow's own image viewer uses =s0, the original JPEG (768x1376 / 1376x768). FlowDeck 0.4.8 saved the tile URL, so a 9:16 batch came back as 286x512.
Fix (FlowDeck image 0.4.9): captureImage rewrites a trailing =s<N>[-opts] to =s0 before fetch/directUrl. Verified live 2026-11-24: =s0 fetch returns 200 image/jpeg at full dimensions with page cookies.
Use when: any FlowDeck output looks small or arrives as webp. Check the saved dimensions against the model's native size after every batch.
