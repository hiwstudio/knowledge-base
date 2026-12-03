---
title: No YouTube API returns a copyright strike count; auditDetails is the only surface and needs an MCN-audit scope
tags: api, channel-workspace, copyright, limits, scopes, strikes, youtube
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: A copyright strike count cannot be read from the YouTube Data API with normal channel scopes. The only endpoint that touches it is channels.list(part="auditDetails"), which returns overallGoodStanding, copyrightStrikesGoodStanding, communityGuidelinesGoodStanding and contentIdClaimsGoodStanding. On 2026-11-22 it returned HTTP 403 "The caller does not have permission" for Throughcut, because the workspace token carries only youtube.force-ssl. auditDetails requires youtubepartner-channel-audit, a scope intended for MCN audits that Google requires be revoked within two weeks of being granted. Do not silently add it.

What CAN be read, and is worth checking first:
- channels.list(part="status") -> privacyStatus, isLinked, longUploadsStatus, isChannelMonetizationEnabled. longUploadsStatus "allowed" is weak corroboration of standing, not proof: strikes do not reliably disable it.
- videos.list(part="status,contentDetails") -> uploadStatus, rejectionReason, failureReason, license, regionRestriction, per video.

Why it matters: those per-video flags only describe videos still on the channel. A removed or deleted video returns nothing at all, so a channel can look completely clean through the API while having lost several videos to claims. For Throughcut all 21 live videos came back with zero flags and longUploadsStatus allowed, while three videos were missing entirely and three October rights events sat only in a local CSV.

Use when: asked for strike counts, channel standing, or whether a copyright problem is active. Run the two readable parts, state plainly that the count itself requires Studio and the no-reply@youtube.com strike emails, and hand the owner a pre-filled worksheet (IDs, dates, suspected cause per video) so one Studio pass answers every channel at once instead of a vague "go check Studio". A Content ID block is not a strike; a removal on a legal request is, and three terminates a channel.

Evidence: scratchpad tc_standing.py output; channel/channels/throughcut/publishing/strike-audit-worksheet-2026-11-22.md; PRO OS/reviews/record_strike_audit_20261122.py.

## Update 2026-11-22 (claude-code)

Owner decision 2026-11-22: do NOT add the youtubepartner-channel-audit scope. The owner reads copyright standing in Studio directly. This is settled — a future agent hitting the 403 on channels.list(part="auditDetails") should report the limitation and hand over a pre-filled worksheet, not propose or request the scope again, and must never add it to an existing token grant without a fresh explicit instruction.

Standing route for this question: run the two readable parts (channels.list part=status, videos.list part=status,contentDetails), state what they do and do not prove, then point at the worksheet pattern in channel/channels/throughcut/publishing/strike-audit-worksheet-2026-11-22.md.
