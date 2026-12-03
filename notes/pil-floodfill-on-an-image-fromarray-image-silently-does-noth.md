---
title: PIL floodfill on an Image.fromarray image silently does nothing - call .copy() first
tags: python, pillow, numpy, image-processing, gotcha, bugfix
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: PIL `ImageDraw.floodfill(img, xy, value)` on an image made with `Image.fromarray(np_array)` silently does nothing on Pillow 12.2 / numpy 2.4 (Python 3.14). The seed pixel is right, there's no error, and the pixel counts before and after are identical.
Why: cost three runs of the Mhidey Empire favicon cut (2026-09-10). The empty mask looked like a bad seed or threshold, and two "fixes" went to the wrong place.
Use when: flood-filling, or writing pixels through ImageDraw or .load(), on any image that came from numpy.
How: call `.copy()` on it first: `ink = Image.fromarray(arr).copy()`. To check, count the fill value in np.asarray(img) right after the fill. With no scipy on this machine, floodfill plus a MaxFilter grow on the filled mask is the quick connected-component select. Seed on solid ink (alpha > 0.95), not on the topmost anti-aliased pixel.
