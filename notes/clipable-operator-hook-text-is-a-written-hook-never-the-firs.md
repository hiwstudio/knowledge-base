---
title: ClipAble operator hook_text is a written hook, never the first spoken line
tags: clipable, caption, hook, operator
project: clipable
agent: hermes
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

What: ClipAble operator brain must write hook_text as a catchy on-screen hook (clipinn write_hooks rules: under 60 chars, never the first spoken sentence). caption is a short posting line under 120 chars, not a transcript recap.
Why: AGENT_OPERATOR skips write_hooks (LLM_ENABLED false). The scoring prompt said hook_text MUST be verbatim, so Kong got long opening lines burned on the video — the same bug write_hooks was built to stop.
Use when: writing brain.py select prompts, or a user says captions are just the start of the clip / too long.
Evidence: kong jobs 116-118 2026-09-18. clipinn/moments.py HOOK_PROMPT.
