---
title: An expired YouTube upload token must be moved aside before --connect will open a browser
tags: youtube, oauth, upload, troubleshooting, channel-workspace
project: channel
agent: grok
confidence: high
created: 2026-08-14
updated: 2026-08-14
---

An expired YouTube upload token cannot be revived with `py upload.py --connect <slug>`.

`auth.creds()` sees an existing token with a refresh_token and calls `c.refresh()` first. Google returns `invalid_grant: Token has been expired or revoked` (Testing-app tokens die ~7 days). That exception is not caught, so the browser flow never starts. `--connect` is not a reconnect ? it is the same refresh path.

Workaround that worked 2026-08-14 on recap-lab: move `tokens/<slug>.upload.json` aside, then `--connect`. With no file, creds() opens the local-server OAuth. Sign in as the channel owner Gmail.

Fix later: catch RefreshError and fall through to InstalledAppFlow.
