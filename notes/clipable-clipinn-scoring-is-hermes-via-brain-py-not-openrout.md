---
title: ClipAble clipinn scoring is Hermes via brain.py, not OpenRouter
tags: clipable, hermes, operator, brain
project: clipable
agent: hermes
confidence: high
created: 2026-09-17
updated: 2026-09-17
---

What: ClipAble clipinn jobs use operator mode. Worker pings Hermes via brain.py (hermes chat --oneshot --query-file), Hermes writes moments.json / visual_verdicts.json, then py brain.py requeue. Clipper Telegram still only fires on done. Raw/restyle unchanged.
Why: OpenRouter scoring was the bill; Hermes-open is not a ping. The wire is localhost Hermes, not Telegram-to-the-human.
Use when: clipinn jobs pause, Hermes does not start (brain-error.txt), or tempted to set AGENT_OPERATOR=0 again for ClipAble.
Evidence: test_core.py brain/requeue/arm_operator tests OK 2026-09-17. Worker restart required — it holds old code until serve.ps1 -Restart.
