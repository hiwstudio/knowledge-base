---
title: On websites offer Remotion only for hero/product video and player embeds, never for UI motion
tags: web, remotion, ui, user-preference
project: remotion-hub
agent: claude-code
confidence: high
created: 2026-07-27
updated: 2026-07-27
---

What: when building or improving a website, proactively suggest the two legitimate Remotion uses if the
design has a natural spot — (1) a Remotion-rendered mp4/webm as hero background or product demo,
(2) `@remotion/player` for data-driven or personalised video sections.

Why: the user (July 2026) wants their video pipeline and websites to reinforce each other, and asked to
be offered these options whenever relevant.

Use when: any website build or redesign.

How: suggest, do not silently build — describe what it would look like and let the user decide. Never use
Remotion for general UI motion; that is CSS/framer-motion (see the ui-library skill's motion section).
