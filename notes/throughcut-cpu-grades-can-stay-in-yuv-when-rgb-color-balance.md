---
title: Throughcut CPU grades can stay in YUV when RGB color balance is unnecessary
tags: ffmpeg, render, performance, throughcut, alpha
project: Throughcut
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: For Throughcut CPU footage assembly, an eq contrast/saturation grade and overlay=format=yuv420 can avoid an unnecessary RGB round-trip when RGB colorbalance is not artistically required. Keep the transparent watermark input RGBA until overlay; output can still be yuv420p.
Why: RGB colorbalance plus overlay format=auto adds conversions to a YUV interview encode. Removing that filter changes the grade, so it must be a deliberate visual choice, not a claim of identical output. Concurrent full-dialogue ASR also competed with rendering in this run; do not assert a universal speedup factor.
Use when: A subtle natural contrast/saturation treatment is sufficient. Inspect actual source skin tones and the composited alpha logo; retain a previous trial and benchmark a short section before committing. Never pre-convert a transparent overlay to YUV and lose alpha.
Evidence: Throughcut jre-2255-zuckerberg-ai-coworkers/qa/render-performance-note.json, graded-opening.jpg and tools/render_picture.py; a two-second bounded benchmark took1.56s, and the final decoded opening retained the transparent logo.
