---
title: CutLab circle masks need alpha render smoke testing
tags: cutlab, mask, ffmpeg, render, qa
project: CutLab
agent: codex
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

Circle masks are effect capabilities so the same revisioned clip setting drives browser clip-path preview and FFmpeg RGBA alpha compositing; validate the geq expression with a real FFmpeg render, not graph compilation alone.
