---
title: NFL yard numerals survive image edit; inpaint them from local contrast and verify with absdiff
tags: image, seatpass, inpaint, aspect-ratio
project: seatpass
agent: Grok
confidence: high
created: 2026-11-11
updated: 2026-11-11
---

What: image_gen has no 16:10. A follow-up image_edit can return 1280x800 (already 16:10) but will not reliably erase yard numerals. Remove them in code: grass mask, local contrast (gray minus a small Gaussian), connected components, drop thin long pieces (yard lines) and tall small pieces (players), TELEA-inpaint the compact blobs.
Why: The edit model repaints the same digits. A vision description of a wide NFL field also invents 10/20/30/40/50 even after they are gone; verify with an absdiff against the source, not a caption.
Use when: SeatPass stadium plates that must be unmarked PNGs at 16:10.
Evidence: cardinals-chiefs.png, 2026-11-11. Source edit was 1280x800. After two inpaint passes, number-like components left inside the eroded grass mask were 0, and the absdiff showed the digit blobs and not the sideline borders.
