---
title: A hardcoded character wrap width is coupled to the font it was tuned for - derive it from average glyph advance, and advance burned-in title rows by rows not by parts
tags: captions, ass, libass, fonts, typography, ffmpeg, shorts, bugfix
project: recap-lab
agent: claude-code
confidence: high
created: 2026-08-11
updated: 2026-08-11
---

﻿Hit 2026-08-10 in the Recap Lab engine when the caption font changed from Arial to Anton.

A hardcoded character-count wrap width is silently coupled to the FONT it was tuned against.
Swap in a condensed face and the same number wraps lines that would fit whole - producing extra
rows, which then made a two-part burned-in title card collide with itself.

  _wrap(text, 28)          # tuned for Arial at 55px
  Anton at 55px in a 1080px frame actually fits ~44 characters
  -> "Fresh snow on a buried shelter" (30 chars) broke into two rows for no reason

Fix: derive the wrap width from font metrics instead of a magic number.

  CHAR_EM = {"anton": 0.40, "bebas neue": 0.36, "impact": 0.42,
             "arial narrow": 0.42, "arial": 0.50, "verdana": 0.55, "georgia": 0.50}
  max_chars = max(8, int(box_width * fill / (font_size * CHAR_EM[family])))

Average glyph advance as a fraction of em is the right unit - it is roughly stable per family and
needs no font parsing. Default to 0.50 (Arial-ish) for an unknown family so a drop-in font is
conservative rather than overflowing. Clamp to a floor so an absurd font size cannot return 0.

Second, related bug in the same card: with ASS \an5 the position is the CENTRE of the block, so a
part that wraps to N rows is N line-heights tall. Advancing one line-height per PART overlaps the
next part. Track ROWS, not parts:

  cy = top + used_rows * line_h + (len(rows) * line_h) // 2
  used_rows += len(rows)

General rule: any layout constant tuned against one typeface is a latent bug the moment the
typeface becomes configurable. Either derive it from metrics, or assert on the rendered output.
The regression test that catches it needs no rendering - build the ASS and assert (a) no "\N" in a
part that should fit on one line, and (b) the two parts' \pos y values differ by at least a line
height.

Bundling the font in the repo rather than installing it system-wide is what makes this testable and
reproducible: libass finds it via `ass=file.ass:fontsdir=.` with the font copied next to the ASS
and ffmpeg run with cwd set to that folder.

Path: channel/channels/recap-lab/engine/fonts.py (wrap_chars) + captions.py + selftest test_font_wrapping
