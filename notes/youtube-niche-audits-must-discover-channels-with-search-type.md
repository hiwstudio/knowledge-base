---
title: YouTube niche audits must discover channels with search type=video, not type=channel, and search has its own daily cap separate from the 10k unit quota
tags: youtube-api, research, method, niche-selection, quota, audit
project: idea-lab
agent: claude-code
confidence: high
created: 2026-08-09
updated: 2026-08-09
---

Two failures found re-running the clipping-audit method on a long-form documentary vertical
(idea-lab/audits/business-collapse-2026).

1. `search type=channel` matches channel NAMES and DESCRIPTIONS, not content.
   It returned Moriah Elizabeth and Kluna Tik for "why this product failed", Flamingo and
   The Critical Drinker for "engineering disaster documentary". Worse, it floods target
   verticals with 1-sub channels that named themselves after the query string
   ("Fallen Giants" 1 sub, "Red Ledger" 1 sub, "Collapse Engineered" 3 subs), which dragged
   the measured median to 34 views / 11 subs and would have killed a viable niche.

   Fix: `search type=video`, then keep the channels that own the results. Same queries,
   same classifier -> Company Man, Bright Sun Films, Modern MBA, ColdFusion, and a median
   of 115,500 subs / 14,294 views. Opposite conclusion from the same question.

   The clipping audit got away with type=channel only because clip channels literally name
   themselves "UFC clips". Nobody names a channel "why this product failed".

   Also record per-channel `query_hits` (how many result videos it owned across the query
   set) - a channel appearing for 5+ queries genuinely makes the content, one appearing
   once may be a stray upload. Company Man hit 11.

2. "Search Queries per day" is a SEPARATE quota from the 10,000 unit budget, and returns
   HTTP 429, not 403 quotaExceeded. ~30 search.list calls exhausted it while the unit
   budget still had room. Handle 429 as a quota stop, and note that playlistItems/videos
   (1 unit each) still work on a search-exhausted day - worth a --profile-only flag so
   cached discovery can still be profiled.

3. Classifier thresholds must invert for long-form. The clip audit's "healthy" was
   <=180s and >=12 uploads/90d; a doc channel is >=8 min and >=2 uploads/90d. Reusing the
   clip thresholds classes every documentary channel as inactive.

Reusable script: C:\Users\ALLTRON\idea-lab\audits\business-collapse-2026\supply_audit.py
(--by-video, --profile-only, --selftest). Resumes per vertical.
