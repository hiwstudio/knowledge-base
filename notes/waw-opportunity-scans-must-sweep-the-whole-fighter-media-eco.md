---
title: WAW opportunity scans must sweep the whole fighter-media ecosystem (podcasts, talk shows, result moments) via yt-dlp flat-playlist, not just event pressers
tags: youtube, opportunity-research, warriors-at-war, clipping, yt-dlp, sourcing
project: channel
agent: claude-code
confidence: high
created: 2026-09-06
updated: 2026-09-06
---

﻿WAW daily opportunity scans must sweep the WHOLE MMA/boxing media ecosystem, not just event pressers - the old watchlist was ~10 presser/interview channels and left most content on the table (a "0 picks" day happened while a full results card was clippable).

What: On 2026-09-06 operator feedback forced a rebuild of channels/warriors-at-war/strategy/research-profile.md into six source categories: (A) promotion/event channels for pressers + octagon/ring interviews + "wins by KO/decision" result-moment splits, (B) fighter-OWNED podcasts (Bisping Believe You Me, Usman/Cejudo Pound 4 Pound, Cormier/Sonnen Good Guy Bad Guy), (C) third-party podcasts that host fighters (JAXXON/Rampage, The MMA Hour), (D) talk/debate shows (Helwani show, DAZN Beyond The Bell), (E) trend signals, (F) career/doc features. Every scan sweeps ALL six.

Why: channel needs enough verified opportunity to post daily; nearly every top fighter has a channel/podcast, and result moments + pundit reactions + fighter-pod callouts are a huge steady stream the presser-only lens ignored.

Use when: running the WAW opportunity-research playbook. Do NOT rely on WebSearch alone - it misses fresh uploads and returns wrong-year videos of recurring events (it served a 2025 UFC Paris presser as fresh). Each scan: yt-dlp --flat-playlist --playlist-end 15 over the watchlist channels /videos to see what actually went up, then yt-dlp --skip-download to date-verify. On 09-06 the flat-playlist sweep found 5 verified top picks WebSearch had missed (incl the Katie Taylor retirement speech flagged "no video yet" 3 scans running).
