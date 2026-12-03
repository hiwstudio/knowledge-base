---
title: Separate CutLab render revision from scene approval revision
tags: cutlab, approval, render, throughcut
project: Throughcut
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

CutLab scene approval flags can be committed as metadata without rerendering when no timeline or media operations change. Record the rendered timeline revision separately from the scene-approval revision so the approved media revision is explicit in production metadata.
