---
title: Remotion renders leak per-render asset dirs into AppData Local Temp and never clean up, so one 400MB source became 105 copies and 41 GB
tags: remotion, render, disk, temp, windows, cleanup, gotcha
project: remotion-hub
agent: claude-code
confidence: high
created: 2026-11-28
updated: 2026-11-28
---

What: On 2026-11-28, auditing a full C: drive (919.6 GB used, 32.9 GB free of 952) the single
largest reclaimable item on the whole machine was Remotion render scratch in
C:\Users\ALLTRON\AppData\Local\Temp:

  remotion-v4.0.500-assets<random>\remotion-assets-dir\   98 dirs   ~38-45 GB
  remotion-webpack-bundle-<random>\                      170 dirs   ~8 GB

Hash-confirmed: food-medicine's public\base.mp4 (399.6 MB, 418,994,464 bytes,
SHA256 5570F31C159A...) existed 107 times. 105 of those were stale temp asset copies from
renders on 2026-11-22. One source file = 41 GB of garbage. Each webpack-bundle dir also
carried its own 0.39 GB copy of the same mp4.

Why: Remotion copies every OffthreadVideo/asset into a fresh per-render temp assets dir
and bundles the project's public/ folder per render. A render that is killed, crashes or
OOMs never runs its cleanup, so each attempt leaves a full copy behind permanently. Chunked
rendering (the documented workaround for long renders with large OffthreadVideo sources on
low-memory Windows) multiplies the leak: every chunk process is another render.

Use when: any project that renders with Remotion on Windows, especially chunked renders or
renders that were interrupted.

  - After any render session, check AppData\Local\Temp for remotion-v*-assets* and
    remotion-webpack-bundle-* and delete them. Nothing references them between runs.
  - Budget for it: one 400 MB asset plus ~100 interrupted renders is ~40 GB.
  - Keep large source media OUT of public/ where practical, since public/ is copied into
    every webpack bundle.
  - A render pipeline should sweep these dirs as its own last step rather than trusting
    Remotion's cleanup to run.
  - Before deleting, confirm no render is currently running: a live render is using one of
    these dirs.
