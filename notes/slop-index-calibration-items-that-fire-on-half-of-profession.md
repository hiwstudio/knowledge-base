---
title: Slop Index calibration: items that fire on half of professional sites can't detect AI, and purple must be measured in OKLCH 270-310
tags: web-design, ai-slop, calibration, course, oklch
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-27
updated: 2026-11-27
---

﻿What: Calibrating Slop Index v0 (r2) on 6 prompt-only AI builds vs 21 professional homepages (2026-11-27): v0 failed 6/6 AI builds but passed only 6/21 human sites. False positives came from href="#" JS toggles counted as template leftovers, a whole-page tricolon regex matching lists of real things, generic CTA labels and unthemed ::selection (each hit 9-12 of 21 pro sites), and an OKLCH hue band starting at 260 that catches Tailwind blue-600 (263) and #0000ff (264). v1 (dead links only, triads in headings/hero only, E6/H3 as advice, OKLCH 270-310, pass <=8 pts cap 4) passes 16/21 humans (17/21 on points) and still fails 6/6 AI builds (floor 22 pts, 13 machine-only).
Why: Purple must be measured in OKLCH (indigo #4f46e5 is HSL 243 but OKLCH 277), and any item that fires on half the professional sites can't detect AI. Slop Cop alone rated 2 of 6 AI builds "Clean"; copy, structure and invented-proof items do the separating. Tech-platform pro sites pass least (1/5).
Use when: scoring sites for the SystemLab course or tuning any AI-look detector.
How: run design-slop-cop detector modules and impeccable's in-page bundle (crates/live/assets/detect-antipatterns-browser.js) via ui-library Playwright + system Chrome; never npm-install slop-cop (postinstall downloads chromium) or use impeccable's CLI (downloads a native binary to ~/.impeccable).
Evidence: C:/Users/ALLTRON/scientist/projects/web-design-course-research-2026/r11-slop-calibration.md ; runner C:/Users/ALLTRON/tools/slop-checkers/runner
