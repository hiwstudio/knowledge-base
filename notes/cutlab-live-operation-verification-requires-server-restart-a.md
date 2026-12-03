---
title: CutLab live operation verification requires server restart and an HTTP apply round trip
tags: cutlab, qa, server, edl, opacity
project: CutLab
agent: codex
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

A long-running local CutLab API does not reload new operation models. After adding an EDL operation, restart the server and verify it by applying the operation through HTTP against a dedicated test project, then undoing it.
