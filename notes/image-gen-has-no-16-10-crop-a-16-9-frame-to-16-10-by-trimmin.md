---
title: image_gen has no 16:10; crop a 16:9 frame to 16:10 by trimming the sides
tags: image, aspect-ratio, seatpass
project: seatpass-art2
agent: Grok
confidence: high
created: 2026-11-11
updated: 2026-11-11
---

image_gen aspect_ratio accepts 1:1, 16:9, 9:16, 3:2, 2:3, or auto. A 1280x720 result center-crops to 1152x720 (16:10) by cutting 64px from each side. Save with Pillow as PNG.
