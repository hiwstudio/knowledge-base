---
title: Angle-sheet three-quarter-right: generate left then flip for mirror pair
tags: ugc, identity, sheet, image-generation, imagine
project: nora-vance
agent: grok-cli
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

For three-quarter / profile angle-sheet pairs, Imagine image_edit strongly prefers left-facing yaw (nose to frame-left) even when the prompt asks for right. Multiple retries with explicit geometry checklists still produced left-facing or artifacts (double-face, open mouth).

Working approach for req-0006:
1. Generate a strong three-quarter-left from the canonical face via image_edit (emphasize 50-60 deg yaw, far ear fully hidden, nose breaks far cheek).
2. Produce three-quarter-right as a true horizontal flip (PIL FLIP_LEFT_RIGHT) of that left image so the pair are geometric mirrors as the sheet brief requires.

Tradeoff: hair part and facial moles reverse on the flipped side. Acceptable when the brief says 'exact mirror'; less ideal if identity asymmetries must stay anatomically fixed ? then need a different model or inpainting strategy.

Files only go in packet inbox/; do not self-ingest.
