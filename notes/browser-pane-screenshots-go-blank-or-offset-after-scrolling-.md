---
title: Browser pane screenshots go blank or offset after scrolling - verify long pages with a tall resize_window viewport and forced reveals, not scrollTo
tags: qa, browser-pane, screenshots, web, verification
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: in the Claude desktop Browser pane, screenshots after scrollTo/scrollIntoView can come back blank or offset (page painted as if scrolled a different amount; a modal <dialog> looked like a full blank screen), and IntersectionObserver reveals may not fire for seconds. getBoundingClientRect showed the layout was correct.
Why: wasted two rounds suspecting CSS bugs in the Mhidey Empire drawer and scroll reveals.
Use when: verifying a long page or anything below the fold in the Browser pane.
How: never scroll for screenshots. resize_window to a tall viewport (e.g. 1280x4700), force reveal classes on via javascript_tool for inspection only, and screenshot once. Confirm layout numbers with getBoundingClientRect/getComputedStyle, and check mobile overflow with JS (scrollWidth - innerWidth plus elements whose right edge passes innerWidth).
