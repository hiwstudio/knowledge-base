---
title: WAW: a Clipinn 9:16 can look the right size and still be corrupt — re-render from the segment, don't upload
tags: clipinn, waw, ffmpeg, publishing, qa
project: warriors-at-war
agent: grok
confidence: high
created: 2026-09-06
updated: 2026-09-06
---

Ruiz 9:16 was corrupt (invalid NAL, ~11 fps decode) even though file size looked normal. Segment was healthy. Fix: move the mp4 aside and rerun clipinn on the same project --style blur --font GodOfWar; do not upload the broken file. Probe with Gyan ffmpeg 8, not ImageMagick 4.2 on PATH.
