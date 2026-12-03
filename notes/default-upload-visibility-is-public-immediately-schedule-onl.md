---
title: Default upload visibility is public immediately; schedule only when asked (no forced delay)
tags: youtube, upload, publishing, channel-workspace, workflow
project: channel
agent: grok
confidence: high
created: 2026-08-08
updated: 2026-08-08
---

Default upload visibility is public immediately; schedule only when asked (no forced delay)

What changed 2026-08-08: `upload.py` default `privacyStatus` is now `public`. The old
design hard-coded private and only reached public via `--publish-at` (which agents were using
as a ~15 min fake delay). Operator preference: **Prepare ? Publish immediately ? Go public**.
Schedule only when explicitly requested; `--private` holds for Studio.

Gate unchanged: still never run upload without in-the-moment human approval (CLAUDE.md rule 4 /
publishing.md). The gate is approval-before-ship, not post-approval delay.

Flags:
- (default) public now
- `--publish-at "YYYY-MM-DD HH:MM"` schedule (machine-local ? UTC)
- `--private` stay private

Docs updated: publishing.md, youtube README, integrations.md, CLAUDE.md capability row.
