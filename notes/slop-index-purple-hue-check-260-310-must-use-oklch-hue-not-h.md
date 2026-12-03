---
title: Slop Index purple-hue check (260-310) must use OKLCH hue, not HSL
tags: slop-index, color, css, verification
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-27
updated: 2026-11-27
---

Indigo-600 #4f46e5 is HSL ~243 and violet #7c6aef ~248, so an HSL 260-310 check passes both. In OKLCH they are ~277 and ~285. Compute OKLab (linear sRGB -> LMS cbrt -> a,b; hue=atan2(b,a)) and flag chroma > 0.01. Used in systemlab-web-design-course kit/starter verification.
