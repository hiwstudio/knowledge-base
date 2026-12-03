---
title: Car-ranking Shorts winners share a filling 1-5 board under a Ranking title card, and the public API finds these channels where web search cannot
tags: all-tron, shorts, ranking, competitors, youtube-api, research
project: all-tron
agent: claude-code
confidence: medium
created: 2026-11-22
updated: 2026-11-22
---

2026-11-22/23. Scientist project car-sound-ranking-shorts-playbook-2026: 917 car Shorts from 17 car-ranking channels (YouTube Data API, key only).
- Web search and third-party stats sites (socialblade/vidiq cert errors, consent walls) could not find Shorts-first ranking channels. search.list on the API (videoDuration=short, order=viewCount, publishedAfter) plus the uploads playlist per channel worked in minutes.
- Niche median about 30k views per Short vs All Tron's 1.4k. Grammar: "Ranking ..." title card from frame 0, a 1-5 list filling from the bottom (#1 hidden), one short line per rank, 25-50 s. "Ranking"-first titles median 70k vs 18k (correlational).
- Accuracy-led engine channels have the lowest medians; broad "craziest exhaust", Supra/JDM and brand sound-offs reach far more. All Tron's subs per 1k views (2.25) beat most big channels (0.6-1.4): the gap is reach, not conversion.
- Implemented as ranking-layout-v3/rank3.py (reuses v2 hud.py by swapping its geometry globals); qa.py --layout board checks the active row frame-exactly.
