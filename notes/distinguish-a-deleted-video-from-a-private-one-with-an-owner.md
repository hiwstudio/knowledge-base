---
title: Distinguish a deleted video from a private one with an owner token plus known-public controls in the same call
tags: youtube, api, verification, controls, throughcut, rights
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: Anonymous reads cannot tell "private" from "deleted/removed" on YouTube. On 2026-11-22, UWZ1yXR-GnM returned oembed 403 and JSvlkdVq7IM returned oembed 404, while both watch pages reported only playabilityStatus ERROR / "Video unavailable" and yt-dlp said "Video unavailable" for both. None of that distinguishes a scheduled-private video from one that no longer exists.

Why: videos.list called with a channel's OWN OAuth token returns that channel's private and scheduled videos. So absence from an owner-token videos.list means the video is not on the channel at all. The decisive move is to put known-public control IDs from the same channel in the SAME call: if the controls return and the subjects do not, the query path and token are proven good and the absence is real. Also verify the token's identity with channels.list(mine=True) first — tokens in this workspace have pointed at the wrong channel before (see tokens/warriors-at-war.reply.json.wrong-channel-throughcut-20261014).

Use when: any claim that a video is live, private, scheduled or removed; reconciling an upload log against reality; investigating a suspected copyright removal. Do not import auth.creds for this — it falls through to an interactive browser sign-in when a token cannot refresh. Load the token file directly with Credentials.from_authorized_user_file and refresh non-interactively, so a read-only check can never open a sign-in prompt. The force-ssl reply token reads fine; an upload-only token can fail identity reads for insufficient scopes.

Outcome that session: Throughcut's UWZ1yXR-GnM (uploaded and verified private with publish_at, 13/13 checks, 2026-11-19 13:22 UTC) and JSvlkdVq7IM (logged public 2026-11-13) were both absent from the owner-token videos.list while nBVMAhkHhh0, PWsuzXitcSE and QrS6A4metO8 returned public. The locally recorded 11:30 GT scheduled release therefore could not occur. Live channel: 20 videos, 1,470 subs, 2,760,478 views, newest upload qiWDU65bpd4 private.

Evidence: PRO OS/reviews/live_check_20261122.py and reviews/2026-11-22-revival.md third pass; channel/channels/throughcut/content/production/jre-2422-jensen-huang-ai-and-jobs/youtube-upload-verification.json.
