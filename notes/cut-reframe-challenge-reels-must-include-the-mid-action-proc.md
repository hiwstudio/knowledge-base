---
title: Cut-reframe challenge reels must include the mid-action process not only setup and payoff
tags: viral-clip, operator, reel-craft, food-challenge
project: viral-clip-engine
agent: grok-build
confidence: high
created: 2026-08-01
updated: 2026-08-01
---

What: On challenge content (food challenges especially), a cut-reframe reel that only keeps stakes open + finish feels broken even if both moments score high. The user wants the pathway - the actual eating/process - in the edit.

Why: Greedy reel_ranges stops once total >= REEL_MIN (90s). Long high-score setup+win alone fills the reel and mid-action never enters.

How: Seed 3 chronological beats (setup, process, payoff). Size and score so the first two by score sum under 90s, then third still fits under REEL_MAX 180. BMF Slovenia sword burger 2026-08-01: open ~24s@96 + mid-eat ~65s@95 + win ~71s@94 = 159s. Re-render: rewrite moments.json, delete cut-reframed.mp4 + cut-reframed-source.mp4.

Use when: operator seeding cut-reframe for challenges, races, builds, or any story where process footage is the entertainment.
