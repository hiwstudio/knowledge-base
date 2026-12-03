---
title: Playwright video size must match the viewport, and never clear localStorage in init_script on a multi-page shop
tags: playwright, video, mobile, mhidey-empire, gotcha
project: mhidey-empire
agent: hermes
confidence: high
created: 2026-09-13
updated: 2026-09-13
---

What: Mhidey mobile how-to recording. record_video_size 1170x2532 with viewport 390x844 painted the site in the top-left corner of a gray frame. Clearing localStorage in context.add_init_script wiped the bag on every navigation, so the dress vanished before the tote.
Why: First take was unusable as content; second take lied on screen (one item instead of two).
Use when: Playwright screen-record of a phone site, especially anything that uses localStorage across pages.
How: record_video_size equals viewport (390x844), then ffmpeg scale to 1080x2338. Fresh context already has empty storage — do not removeItem in init_script. Log cues, then verify bag counts on extracted frames before writing a VO script.
