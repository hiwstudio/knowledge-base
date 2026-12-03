---
title: Adopt approved WAW 21-58-21 ranking layout package for All-Tron pure acoustic Shorts
tags: all-tron, waw, ranking, shorts, remotion, layout, template
project: all-tron
agent: gemini
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: Adapted the WAW 21/58/21 ranking template (ranking-blur-21-58-21-v1) into All Tron Ranked Shorts.
Key structure preserved:
- Canvas 1080x1920: top blur y0-403 (21%), sharp picture y403-1517 (1114px height, 58%), bottom blur y1517-1920 (21%).
- Sharp picture: source 1280x720 cropped to 698x720 centered, scaled to 1080x1114 at y=403.
- Grouped header: x72, y302 immediately above the sharp picture boundary (skewed slash, brand label, headline, underline).
- Inside-top countdown rail: x72..x1008 at y421 inside the top of the sharp picture.
- Inside-bottom vehicle card: x72..x1008 at y1310 inside the bottom of the sharp picture (rank numeral, divider, car name, yellow specs, subtle bottom-right attribution).
- Colors & typography: All-Tron Impact + Arial Bold, signature Red (#FF2616), warm yellow (#FFCC00), crisp white, and matte black.
- Remotion renders 5 transparent 1080x1920 PNG overlays via node_modules junction in ~40 seconds.
