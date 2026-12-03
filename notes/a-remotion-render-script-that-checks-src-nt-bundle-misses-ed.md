---
title: A Remotion render script that checks src -nt bundle misses edits in subfolders, so re-renders silently use the stale bundle
tags: remotion, render, bundle, gotcha, bash
project: all-tron
agent: claude-code
confidence: high
created: 2026-12-01
updated: 2026-12-01
---

What: AL-0010's render.sh rebuilt the bundle only when `[ src -nt bundle/index.html ]`. A directory's mtime changes only when entries are added or removed in that directory, so editing src/al0010/Film.tsx left `src` older than the bundle. Four re-rendered chunks used the old bundle and the fixes were missing; QA frame checks caught it.
Fix: rebuild when `find src public -newer bundle/index.html -type f | head -1` returns anything.
Also from the same run: Remotion copies public/ into every bundle, so never junction a footage folder into public/. Cut per-shot proxies from a dumped edit list instead (here 56 proxies, 618 MB, instead of 6 GB of sources).
Use when: any script that reuses a Remotion bundle across renders.
