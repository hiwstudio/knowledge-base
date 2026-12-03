---
title: YouTube agent integration splits into a cheap read side and an already-built write side, and OAuth verification status is what actually breaks it
tags: analytics, api, automation, channel-workspace, oauth, youtube
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-04
updated: 2026-08-04
---

Wiring an agent to YouTube is two separate jobs with very different costs.

**Read side (missing here):** YouTube Analytics API gives views, watch time, traffic sources and the
audience-retention curve (`audienceWatchRatio` over `elapsedVideoTimeRatio`) — that curve is the only
metric that changes how we write hooks, so it is the one worth automating. Impressions and impression
CTR are believed to be Studio-only and absent from the public Analytics API; verify with the API
Explorer before designing any dashboard around CTR. Community posts have no public API at all.

**Write side (already exists):** the `publish` skill already owns metadata -> thumbnail -> gated
upload via Data API v3. Never build a second uploader.

**The two gotchas that bite after the code works:**
- An OAuth app left in "Testing" mode expires refresh tokens after ~7 days, so a scheduled job dies
  silently a week after it ships.
- Uploads from an unaudited API project can be forced to private regardless of the visibility you set.
Both are verification-status problems, not code problems — settle them before scheduling anything.

Quota is a non-issue for reads (1 unit/call against 10,000/day); an upload is ~1600 units.

Verdict logged in idea-lab/decisions.md 2026-08-04: adopt read side into agent-os Channel Hub, which
already renders per-brand vault notes — write numbers into the note, not into a new service.

## Update 2026-08-04 (claude-code)

Wiring an agent to YouTube is two separate jobs with very different costs.

**Read side (missing):** YouTube Analytics API gives views, watch time, traffic sources and the
audience-retention curve (`audienceWatchRatio` over `elapsedVideoTimeRatio`). Impressions and
impression CTR are believed to be Studio-only and absent from the public Analytics API — verify with
the API Explorer before designing around CTR; the fallback is a manual Studio CSV export. Community
posts have no public API at all.

**Write side (already exists):** the `publish` skill already owns metadata -> thumbnail -> gated
upload via Data API v3. Never build a second uploader.

**Where it belongs:** the Channel Workspace (`C:\Users\ALLTRON\channel`), not agent-os. Its
`workspace/playbooks/growth-review.md` already tells the agent to pull numbers into
`channels/<slug>/analytics/analytics-log.csv` by hand, and nothing under `channel/` touches an API.
So the integration is not a new feature — it is the missing writer for a file the workspace already
reads. Note the mismatch: that playbook's diagnostic order starts Impressions -> CTR, which are the
two metrics the API does not give, so the automation covers steps 3-4 only.

**The two gotchas that bite after the code works:**
- An OAuth app left in "Testing" mode expires refresh tokens after ~7 days, so a scheduled job dies
  silently a week after it ships.
- Uploads from an unaudited API project can be forced to private regardless of the visibility set.
Both are verification-status problems, not code problems — settle them before scheduling anything.

Quota is a non-issue for reads (1 unit/call against 10,000/day); an upload is ~1600 units.

Verdict logged in idea-lab/decisions.md 2026-08-04. Routing lesson: idea-lab/projects.md did not list
the Channel Workspace, which caused a misroute to agent-os first — now added.
