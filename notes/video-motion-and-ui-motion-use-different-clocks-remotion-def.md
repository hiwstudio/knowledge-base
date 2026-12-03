---
title: Video motion and UI motion use different clocks; Remotion default spring is a bounce not a premium default
tags: remotion, motion-design, timing, technique
project: remotion-hub
agent: grok
confidence: high
created: 2026-08-18
updated: 2026-08-18
---

What: UI motion research (NN/g 100-500ms, enter longer than exit, Material short tokens 50-200ms) is the clock for product/SaaS mocks, not for watched video. Titles, kinetic type, and cinematic camera clock off the Timing Map / beat. Remotion default spring (mass 1, damping 10, stiffness 100) bounces; editorial overlays want damping ~200 and overshootClamping.

Why: Mixing the two regimes is how a "cinematic title" gets a 280ms product pop, and how a button gets a 1-second settle. ChatGPT's unsourced 12-20 frame title recipe sits in the UI band.

Use when: setting spring() or interpolate() durations, writing a title/L3, or anyone quotes a single universal motion duration.

Evidence: NN/g Laubheimer 2020-02-09; Val Head 2016-05-05; Remotion measureSpring damping 200 ~23f @30fps; scientist/projects/motion-design-craft-2026.
