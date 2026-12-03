---
title: Headless Edge/Chrome screenshots below ~500px wide render a wider layout and crop it, so verify mobile with JS overflow checks in an emulated viewport
tags: web, qa, screenshots, headless, mobile, windows
project: verafab
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

What: `msedge --headless=new --window-size=390,N --screenshot` on this machine produced mobile captures whose
text ran off the right edge. It looked like a real overflow bug, but the headless window has a minimum width of
about 500px: the page lays out at that width and the capture is cropped to 390.

Proof (2026-09-10, Verafab site): the same pages in the Browser pane with resize_window preset "mobile" (375px)
reported scrollWidth === clientWidth and zero elements with a right edge past the viewport, on all 10 pages.

How to apply:
- Desktop full-page QA: headless Edge with a tall --window-size (e.g. 1440x9000) works well. A tall window also
  triggers every IntersectionObserver scroll-reveal, so nothing stays invisible. Trim the trailing background
  and slice into ~1800px chunks with PIL before reading.
- Mobile QA: don't trust sub-500px headless captures. Use the Browser pane's mobile preset and run JS:
  compare documentElement.scrollWidth to clientWidth, and list elements whose getBoundingClientRect().right > width.
- Browser pane gotchas: while the pane is hidden, scrolled screenshots come back blank (no repaint). Also, every
  Write of an .html/.svg opens a pinned file-preview tab that can't navigate. Close those before preview_start
  hits the tab cap.
