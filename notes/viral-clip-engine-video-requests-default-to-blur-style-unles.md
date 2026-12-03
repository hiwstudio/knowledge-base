---
title: Viral Clip Engine video requests default to blur style unless the operator names another
tags: viral-clip, style, blur, operator, defaults
project: viral-clip-engine
agent: grok
confidence: high
created: 2026-08-08
updated: 2026-08-08
---

When the operator asks to make a video (clip, reframe, cut-reframe, or any Viral Clip Engine run), always use style **blur** unless they explicitly name another style (center, split, face).

Do not pick face/center/split for ""variety"" or ""different visual approach"" on alternate reels ? different content/moments is enough for a second cut. Pass `--style blur` (or rely on engine default if it is already blur) every time.

Only deviate when the user says e.g. ""use face"" or ""split style"".
