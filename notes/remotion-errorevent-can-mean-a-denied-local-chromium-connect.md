---
title: Remotion ErrorEvent can mean a denied local Chromium connection rather than a dependency mismatch
tags: remotion, windows, sandbox, render
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-12
updated: 2026-10-12
---

What: Remotion ErrorEvent in the Codex Windows sandbox exposed connect EACCES to its own Chromium DevTools localhost WebSocket in verbose logs.
Why: The browser was available and code bundled; the local socket connection was denied. SoftwareANGLE alone produced the same denial. An accompanying zod version warning did not establish causation.
Use when: A local Remotion render fails after bundling/browser discovery; inspect verbose error details before changing shared dependencies.
Evidence: HIW life-figured-out-01 opening graphics S003, S007 and S008 rendered with unchanged installed dependencies after scoped local render access; root Remotion4.0.481 and zod3.25.76 were preserved.
