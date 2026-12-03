---
title: Check CutLab's live Studio port before reusing a localhost project link
tags: cutlab, localhost, remotion, port, studio
project: CutLab
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: When a CutLab project URL returns a Remotion temp-bundle 404, check which local port currently serves Studio and use that port for the project route.
Why: A localhost port can belong to another preview server; the CutLab Next.js Studio may have selected a later free port.
Use when: `/p/<project-id>` returns a missing `remotion-webpack-bundle` path instead of the CutLab editor.
Evidence: In this session, `http://localhost:3000/p/proj_0m3okm4x` returned the Remotion-path 404, while `http://localhost:3002/p/proj_0m3okm4x` returned CutLab HTML with HTTP 200; the project API remained available on 8787.
