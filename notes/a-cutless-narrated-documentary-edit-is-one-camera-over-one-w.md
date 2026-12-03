---
title: A cutless narrated documentary edit is one camera over one world with never-still holds and marks locked to the spoken word
tags: technique, pacing, remotion, motion-design, documentary
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-11-28
updated: 2026-11-28
---

What: Measured on youtu.be/e2Fykz51Nxg (40s code-built demo): one whole-frame jump (a stamp flash), 99% of frames moving, camera median 16 %width/s. Circles/underlines START 0-0.15s after the spoken word; a stamp makes CONTACT on it. Travel ~1.3s, holds keep creeping toward the next station.
Why: Position carries order, motion is fast only between ideas, and the phrase is marked on the artifact instead of retyped.
How: remotion-hub/motion-library/templates/continuous-world-documentary.md (recipe) + continuous-world-camera / word-locked-annotation (.tsx + .check.ts). Use quintic Hermite between stations: a cubic with a short travel produced a visible velocity kink that the self-check caught. Keep neighbouring stations about 0.7 frame-widths apart or travel shows bare ground.
Use when: narrated history, tech-origin or investigation videos with real artifacts. Lab-proofed only; no production has shipped with it.
