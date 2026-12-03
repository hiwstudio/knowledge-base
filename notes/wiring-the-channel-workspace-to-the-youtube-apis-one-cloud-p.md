---
title: Wiring the Channel Workspace to the YouTube APIs: one Cloud project, one token per channel, and impressions/CTR genuinely do not exist in the Analytics API
tags: analytics, api, channel-workspace, comments, oauth, reporting, troubleshooting, youtube
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-10-14
---

Setting up YouTube API access for the Channel Workspace, verified end to end on Recap Lab 2026-08-04.

**Shape:** one Google Cloud project + one client_secret.json covers every channel. Channels sit on
separate Gmail accounts, so each needs its own sign-in and its own token file
(`workspace/integrations/youtube/tokens/<slug>.json`). Adding a channel = add its Gmail as an OAuth
test user + `py auth.py <slug>`.

**Three failures in order, all console-side, none code-side:**
1. `Error 403: access_denied` at sign-in = that Gmail is not in OAuth consent screen -> Audience ->
   Test users. It must be the account that OWNS the channel, not your main address.
2. `403 accessNotConfigured / has not been used in project N` = the API is not enabled. Data API v3
   and Analytics API are two separate enables; enabling one is the easy miss.
3. The token is whoever signed in, not whoever you meant — a wrong account connects the wrong channel
   silently. Always print the channel name as the check.

**Confirmed metric gap (tested, not assumed):** `impressions` and `impressionClickThroughRate` return
HTTP 400 "invalid metric" from the Analytics API, while other metrics on the identical call succeed.
Impressions and CTR are Studio-export only. Available and working: views, estimatedMinutesWatched,
averageViewDuration, averageViewPercentage, subscribersGained.

**Windows detail:** the OAuth flow prints "authentication flow has completed" in the BROWSER while the
terminal holds the real result — ask for the terminal output, or verify the saved token separately
with a script that never launches a flow (a plain `creds()` call will silently open a browser and
block for minutes if the token is bad).

Still open: whether Testing-mode consent screens expire the refresh token after ~7 days. Connected
2026-08-04; re-check ~2026-08-11 before scheduling any recurring job.

## Update 2026-08-06 (claude-code)

Setting up YouTube API access for the Channel Workspace, verified end to end on Recap Lab 2026-08-04/06.
Scripts live in `channel/workspace/integrations/youtube/` (auth.py, pull.py, comments.py).

**Shape:** one Google Cloud project + one client_secret.json covers every channel. Channels sit on
separate Gmail accounts, so each needs its own sign-in and token (`tokens/<slug>.json`). Adding a
channel = add its Gmail as an OAuth test user + `py auth.py <slug>`.

**Three console-side failures, in the order they hit:**
1. `Error 403: access_denied` at sign-in = that Gmail is not in OAuth consent screen -> Audience ->
   Test users. Must be the account that OWNS the channel, not your main address.
2. `403 accessNotConfigured` = the API is not enabled. Data API v3 and Analytics API are two
   separate enables; doing only one is the easy miss.
3. The token is whoever signed in, not whoever you meant. Print the channel name as the check.

**Confirmed metric gap (tested):** `impressions` and `impressionClickThroughRate` return HTTP 400
"invalid metric", while other metrics on the identical call succeed. Impressions and CTR are
Studio-export only. Working: views, estimatedMinutesWatched, averageViewDuration,
averageViewPercentage, subscribersGained.

**Comments have no read-only OAuth scope.** commentThreads.list refuses `youtube.readonly` with
`insufficientPermissions` — both the channel-wide `allThreadsRelatedToChannelId` form AND the
per-video `videoId` form require `youtube.force-ssl`, which also grants posting and deleting.
Read them with a plain restricted API key instead: public data, no writable token on disk, and
immune to OAuth token expiry. Only request force-ssl at the moment you actually post.

**The bug worth remembering:** a broad `except HttpError: return []` around the comment fetch turned
a scopes failure into "0 comments" and looked completely healthy — the API said 18. Swallow only the
specific expected reason (`commentsDisabled`), let everything else crash. On any read integration, a
quiet zero is a bug until reconciled against a second source. Reconciliation caveat: YouTube's
`commentCount` statistic is cached and lags, and counts replies, so top-level+replies vs commentCount
being off by one is normal.

**Windows detail:** the OAuth flow prints "authentication flow has completed" in the BROWSER while
the terminal holds the real result. Verify a saved token with a script that never launches a flow —
a plain `creds()` call silently opens a browser and blocks for minutes if the token is bad.

Still open: whether Testing-mode consent screens expire the refresh token after ~7 days. Connected
2026-08-04; re-check ~2026-08-11 before scheduling any recurring job. The comment inbox is unaffected
either way because it uses the API key.

## Update 2026-10-14 (codex)

What: Clarification verified 2026-10-14: current Analytics v2 integration rejects impressions/CTR, but the separate YouTube Reporting API documents video_thumbnail_impressions and video_thumbnail_impressions_ctr. Studio-only is too broad across all APIs.
Why: Live Data API counters and delayed Analytics also have different freshness. A recent breakout can have live views but no dated retention, traffic or subscriber attribution yet; inspect the last daily row and never label unavailable reports as zero performance.
Use when: Reviewing channel growth or designing CTR access. Keep current counters and reporting windows separate, and do not infer thumbnail causation from views alone. SUBSCRIBER traffic means home/subscription-feed discovery, not subscriber status.
Evidence: Throughcut analytics/reviews/2026-10-14.md and snapshots/2026-10-14; https://developers.google.com/youtube/reporting/v1/reports/metrics ; https://developers.google.com/youtube/analytics/reference/reports/query ; https://developers.google.com/youtube/analytics/dimensions.
