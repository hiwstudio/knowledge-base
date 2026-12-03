---
title: Freeze a renderer's default output as golden files before refactoring it, and verify visual changes on frames that actually contain the changed layer
tags: clipinn, clipable, testing, golden-files, subtitles, ass, method, qa
project: clipinn
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

Learned 2026-09-11 adding six text looks (colours, box, fonts, UPPERCASE, karaoke) to the clipinn ASS subtitle builder behind ClipAble.

1. Capture golden output BEFORE touching the code. The builder had a hard coded header and emitters; the new styling replaced both. Before any edit, render five representative scenarios (caption top in a blur band, phrase mode, middle caption in Impact, subtitles only, caption only) with the untouched code and save the .ass files. Then the refactor has an objective bar: the unstyled path AND an explicitly chosen Classic preset must equal the golden files byte for byte. Without the pre-change capture, "classic looks the same" is an opinion.

2. A frame check proves nothing if the frame does not contain the layer. The first verification render grabbed a frame at 3.2s of a window 20s into the segment. It showed every caption correctly and NO subtitles in any of the six looks, because that window was silent drone b-roll. Pick the window by speech density from the timing map, then grab the frame at the midpoint of an actual spoken word from the words cache. The second render showed the box, the karaoke highlight and the yellow word, which the first could not.

3. Module level config shared across jobs needs every new global in the reset list. ClipAble resets a tuple of clipinn config names before each job. SUB_FONT and ACTIVE_FONT_FILE were never in it, so a job that chose no font rendered in the previous job's font. Any new config global (TEXT_STYLE here) must be added, with a test that runs job A with a value then job B without and asserts the pristine value.

4. ASS specifics that bite: colours are &HAABBGGRR with alpha as transparency (yellow is &H0000FFFF); BorderStyle 3 paints the background box with OutlineColour and uses Outline as padding, so a layer cannot have both; the render dir only got one custom font file, so a second layer font silently fell back until install_into copied both.

5. CSS: details[open] summary .chev also matches a summary nested inside an open outer details. Use details[open]>summary .chev.
