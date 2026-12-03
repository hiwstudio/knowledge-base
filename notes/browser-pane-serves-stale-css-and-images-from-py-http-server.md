---
title: Browser pane serves stale CSS and images from py http.server after edits - fetch with cache reload then reload before judging a CSS change
tags: qa, browser-pane, cache, web, verification, gotcha
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: the Claude desktop Browser pane caches styles.css and images served by `py -m http.server`. After an edit, a plain navigate or location.reload() can still render the OLD stylesheet. On Mhidey Empire (2026-09-10) a new CSS-mask logo measured 0x0 and a hero rule looked deleted, even though the files were correct.
Why: stale CSS looks exactly like a CSS bug (new classes have no rules, old rules still apply), so you end up debugging code that is already right.
Use when: an edit to CSS/JS/images "does nothing" in the Browser pane, or measurements match the previous version.
How: in javascript_tool run `await Promise.all(['styles.css','site.js','logo.png'].map(u => fetch(u, {cache: 'reload'}))); setTimeout(() => location.reload(), 50)`, wait ~2s, then measure again. The tell: getComputedStyle shows the old values and the new selectors match nothing.
