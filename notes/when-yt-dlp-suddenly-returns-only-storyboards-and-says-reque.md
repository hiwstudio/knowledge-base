---
title: When yt-dlp suddenly returns only storyboards and says Requested format is not available, update yt-dlp before blaming the sign-in cookies
tags: yt-dlp, youtube, clipinn, download, debugging
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-26
updated: 2026-11-26
---

2026-11-26: all 33 source downloads failed through Clipinn (`--cookies-from-browser firefox`). `-F` listed only `sb0` storyboards; without cookies YouTube asked for a bot check, which made it look like an expired Firefox session. It was not: the owner was signed in. yt-dlp 2026.10.10 was stale; `python -m pip install -U --pre "yt-dlp[default]"` (2026.11.24) restored 15+ video formats with the same cookies.

How to apply: update yt-dlp first, then retest with `-F`. Only ask the owner about sign-in if a current build still fails. Separate, intermittent failure on a low-memory PC: the bgutil PO-token script timing out at 15 s; retrying succeeds.
