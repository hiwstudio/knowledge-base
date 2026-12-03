---
title: WAR RANKED full-width picture strips can sit over muted-source blur tracks in CutLab
tags: waw, war-ranked, cutlab, blur, portrait
project: waw
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: A portrait WAR RANKED frame can show the full-width landscape fight image over a softly blurred duplicate of the same selected source window.
Why: CutLab stacks video tracks bottom-up; a center-cropped lower video track with the blur effect fills portrait space, while an uncropped foreground fits the landscape frame to canvas width.
Use when: Fight details are being lost to a vertical center crop but a vertical deliverable is still required; manually crop baked-in side bars on any affected source.
Evidence: CutLab project proj_fe0nz5vu revision 24 rendered a 65.02-second 1080x1920 preview; all five rank states were inspected. Solo the foreground video track to keep background duplicates visual-only, because CutLab track solo gates audio while leaving non-muted video tracks composited.
