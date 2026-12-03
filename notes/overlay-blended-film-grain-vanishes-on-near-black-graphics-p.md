---
title: Overlay-blended film grain vanishes on near-black graphics plates, so dark plates fail freezedetect even with a slow push; give plates their own screen-blend grain
tags: remotion, render-qa, freezedetect, grain, motion-design, gotcha
project: all-tron
agent: claude-code
confidence: high
created: 2026-12-02
updated: 2026-12-02
---

AL-0010 (2026-12-02). After adding a capped 0.35 %/s push to every plate, freezedetect (n=-60dB, d=2) still flagged 11 holds, all on dark ink plates (#0B0C0E ground, thin lines, small type).

Why: freezedetect compares each frame against the frame where the freeze began, using the mean absolute difference across the whole frame. On a frame that is ~95% flat near-black, a sub-pixel push changes almost no pixels. The global film grain was `mixBlendMode: overlay`, and overlay on a near-black base returns near-black, so the grain contributed nothing there. Footage was fine because overlay grain shows on mid-tones.

Fix: inside the plate host, add a separate feTurbulence grain layer with `mixBlendMode: screen` at opacity 0.05, seeded by frame. This lifts black by ~4 levels (Y 24.5 -> 28.2), reads as fine film texture, and took a 6 s test span from 2 freezes to 0. Test one span before a full re-render.

Also: a push with a cap (e.g. z max 6%) goes still again once a plate outlives the cap, so grain, not a bigger push, is the reliable floor.
