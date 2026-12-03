---
title: Light the real ink on a document photo by Lab contrast against a local median background, and drop thin straight blobs as scratches
tags: remotion, image-processing, documentary, technique, opencv
project: sick-day-ostracon-short
agent: claude-code
confidence: medium
created: 2026-11-29
updated: 2026-11-29
---

What: To make "names in black, excuses in red" literal on British Museum EA 5634, the masks came from the photo itself. Fixed HSV thresholds found 0.09% red (faded ochre is low-saturation); per-pixel Lab difference vs a 31px median-blurred background found the red strokes (dA > 7 and dA > 0.6|dB|). Black: dL > 30 AND dB < -2 (ink is blue-black; scratches are neutral) and reject components whose minAreaRect is > 4:1 and > 14px long. GrabCut + "dark and grey" removes the cast shadow for the cutout.
Use: export tinted RGBA layers (colour baked in so <Img> handles loading) and the largest red clusters as JSON so arrows and pen circles point at real ink.
Code: remotion-projects/sick-day-ostracon-short/scripts/stone.py. Checked visually on one photo only.
