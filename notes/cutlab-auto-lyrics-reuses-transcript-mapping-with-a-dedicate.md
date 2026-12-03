---
title: CutLab Auto Lyrics reuses transcript mapping with a dedicated karaoke track
tags: cutlab, captions, lyrics, transcript, karaoke
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab Auto Lyrics can reuse the existing analyzed-word and source-to-timeline caption planner, but it should be a distinct EDL operation that creates a dedicated caption track. Use shorter phrases (default four words), a tighter 350ms gap break, and the Karaoke Lyrics capability so browser preview and ASS export match. Mapping against every timeline use of the source asset correctly produces lyrics when the same vocal clip appears more than once.
