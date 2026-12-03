---
title: WAW opportunity scans must return yt-dlp-verified YouTube watch URLs, never articles or HLS
tags: youtube, opportunity-research, clipping, warriors-at-war, yt-dlp
project: channel
agent: grok
confidence: high
created: 2026-08-30
updated: 2026-08-30
---

WAW opportunity scans must return yt-dlp-verified YouTube watch URLs, never articles or HLS streams.

What: The first 2026-08-30 WAW opportunity scan ranked MMA Fighting/talkSPORT articles and PFL S3 HLS as sources. Clipinn and the channel's scan convention need a YouTube video ID. The rerun dumped watchlist channel /videos with yt-dlp --flat-playlist, then re-checked every Top Pick / Worth Watching ID with --skip-download (date, duration, views, channel). Official Duel Arena PFPC 3c091bKuRmo was rejected because yt-dlp said the live event had not started.

Why: An opportunity the operator cannot paste into Clipinn is not an opportunity. Website copy and promotion HLS look like sources and are not.

Use when: Running workspace/playbooks/opportunity-research.md for warriors-at-war (or any clipping channel). If a story only exists as an article, demote it until a YouTube interview/presser ID exists.

Evidence: channels/warriors-at-war/content/opportunities/2026-08-30-scan.md (rerun) vs the article/HLS first pass; 2026-08-28 and 2026-08-29 scans already documented WebSearch + article fetch + yt-dlp ID check.
