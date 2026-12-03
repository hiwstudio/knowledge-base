---
title: Never loop AI video clips in Remotion explainers: match shot duration to clip length for zero-replay progression
tags: remotion, video, animation, motion-design, timing
project: human-is-weird
agent: gemini
confidence: high
created: 2026-10-29
updated: 2026-10-29
---

In Remotion explainers combining AI video generation (e.g. 6-second clips) with Ken Burns stills:
1. Never place a short video clip inside a longer shot sequence with loop enabled. Looping AI-generated motion causes visual resets that break viewer immersion, especially in hook scenes.
2. Instead, omit loop, set playbackRate to 1.0, and split the sequence on sentence boundaries so each video clip plays exactly once for its full duration (~5-6s), cutting cleanly on beat to the next angle/plate.
3. Start explainers with a wide, cinematic physical establishing shot to anchor the environment before cutting into character closeups and animated moments.
