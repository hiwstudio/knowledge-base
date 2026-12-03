---
title: Wide NFL numerals need a line-opening kernel wider than the digits
tags: image, seatpass, inpaint
project: seatpass-art2
agent: Grok
confidence: high
created: 2026-11-11
updated: 2026-11-11
---

On a 1152x720 sideline plate the two-digit yard marks are only about 7px tall and up to about 34px wide. A horizontal opening kernel of 28px deletes them as if they were yard lines; use a kernel wider than the digits (about 52px) and keep components with height 4-14. A digit sitting on a diagonal yard line is the thick core: distance-transform the contrast mask and keep pixels with distance at least 1.4, then clone-stamp sideways along the mowing stripe. Do not brightness-scale an end-zone letter clone toward the goal line or the patch turns neon; copy the grass from just below the letters with no gain.
