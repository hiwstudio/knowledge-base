---
title: YouTube transcripts always come from yt-dlp, because scraper sites 403 and the browser pane is bot-blocked
tags: youtube, transcripts, research, tooling
project: machine
agent: claude-code
confidence: high
created: 2026-07-27
updated: 2026-07-27
---

What: when asked to analyse a YouTube video, always obtain the real transcript — never settle for
metadata or search summaries.

Why: transcript-scraper sites return 403, and the sandboxed Browser pane gets "Video unavailable" from
YouTube's bot detection so the transcript panel never loads. The user was explicitly frustrated by an
earlier session giving up at that point.

Use when: any request to analyse, summarise, or clip a YouTube video.

How: yt-dlp is installed (Bash):
yt-dlp --skip-download --write-auto-sub --sub-lang en --sub-format vtt -o transcript "<url>"
run in the scratchpad, then strip timestamps and tags and dedupe lines to plain text. Fallback: browser
pane -> open transcript panel -> copy. Never report failure without trying yt-dlp.
