---
title: Podcast ad removal must inspect picture transitions as well as spoken sponsor words
tags: video, editing, qc, throughcut, ads
project: Throughcut
agent: codex
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

What: Podcast sponsor graphics can begin before the transcript’s first sponsor word. In the Cox2217 passage, sponsor picture was already present by531.7s, while “this episode” began at the official caption time532.04s. Final frame review caught the retained graphic; the cut was shortened to a clean531.50s edge after the complete information sentence.
Why: Spoken and visual segment boundaries can lead each other. A correct dialogue cut is not proof of an ad-free picture, just as ASR token timing is not a phonetic measurement.
Use when: Removing source sponsors or other graphics. Inspect every encoded frame around joins, compare original dialogue and clean-camera boundaries, then recalculate frame/sample maps. Keep picture and sound EDLs explicit; never expose a few ad frames while preserving a pause.
Evidence: Throughcut jre-2217-cox-information-paradox/qa/ad-enter-contact.jpg and superseded-v1/final-contact-1.jpg. The rejected first render remains in export/review-v1.mp4; final selection is recorded in edit-plan.json and production/audio-edl.json.
