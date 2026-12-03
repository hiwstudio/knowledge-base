---
title: Outfit master 3/4-left: dress front first if two-image yaw edit fails
tags: ugc, identity, outfit, master, image-generation
project: nora-vance
agent: grok
confidence: high
created: 2026-08-12
updated: 2026-08-12
---

What: Two-image image_edit (full-body + three-quarter-left face) failed twice with API send error; dressing the front first, then a single-image rotate to 3/4-left, succeeded.
Why: The multi-ref call is flaky on this stack. Outfit lock is cheaper on the already-dressed front (images/1) than on a fresh two-ref yaw.
Use when: nora-vance purpose=master outfit, three-quarter-left slot empty after a two-image fail, or any inbox candidate-2 missing.
Evidence: nora-vance/req-0034 ? first two-image 3/4-left calls failed; images/6.jpg from images/1.jpg became inbox/candidate-2.jpg. Three-quarter-right two-image (full-body + face-v1-three-quarter-right) still worked first try (images/3.jpg).
