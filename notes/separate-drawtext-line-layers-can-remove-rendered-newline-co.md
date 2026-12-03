---
title: Separate drawtext line layers can remove rendered newline control boxes
tags: ffmpeg, drawtext, windows, video
project: all-tron
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: In AL-0006, this machine's FFmpeg drawtext textfile path displayed CRLF controls as two boxes and LF as one; separate single-line layers removed them.
Why: Correct-looking source text did not guarantee the intended rendered glyphs. Newline normalization alone was insufficient in this specific filter/build path.
Use when: A multiline overlay has square control glyphs. Inspect decoded output; use independent line layers with explicit positions and repair only that shot.
Evidence: AL-0006 preserved v1/v2/v3 exports, qa/opening-title-v3.png, seven final v3 contact sheets; final MP4 SHA starts 035b9d16, no remaining title boxes in reviewed frames.
