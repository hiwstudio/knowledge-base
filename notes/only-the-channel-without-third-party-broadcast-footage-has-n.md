---
title: Only the channel without third-party broadcast footage has no copyright history; the others each lost videos
tags: youtube, rights, copyright, portfolio, format-risk, channel-workspace
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: Reconciling four channels' upload logs against live state on 2026-11-22 produced one pattern. All Tron: 15 logged IDs, all 15 publicly available, zero rights events ever recorded. Throughcut: 3 videos gone with no recorded reason plus 3 October rights events (SuperBam Inc. content claim, a block then owner deletion, a copyright block). RecapLab: 40 of 48 available, 3 gone with Content ID blocks recorded and 3 gone unexplained including its very first upload. Warriors at War: terminated for multiple third-party copyright claims, 7 Shorts removed within 90 minutes on 2026-10-24.

Why: All Tron is the only one of the four that does not build on third-party broadcast footage — it uses manufacturer footage and its own POV re-cuts, and it is the only one with a clean record. Throughcut keeps original podcast audio under a transformation layer and has survived with losses. RecapLab and Warriors at War used broadcast/edited source material most directly and were hit hardest. Format exposure, not luck, predicts the outcome. Tangent Tapes was approved to proceed as an explicitly zero-transformation compilation format after failing the policy screen, which puts it at the Warriors at War end of this scale before it has published anything.

Use when: evaluating a new channel format, or deciding whether to resume a dormant one. Read rights events across all channels as one sequence; a block on one channel is a format signal for every channel sharing that source type. Note a Content ID block is NOT a strike while a removal on a legal request is, and local logs here do not distinguish them — only the Studio copyright page and the strike emails can, so the active strike count per channel must come from the owner.

Method caveat that matters: All Tron and RecapLab tokens all fail with invalid_grant, so those two passes were anonymous public oEmbed checks. A 404 proves "not publicly available" only; private, deleted and removed are indistinguishable without an owner token, and rows logged private must not be counted as findings. Always include known-public control IDs in the same run so a wall of 404s cannot be mistaken for a working check.

Evidence: channel/channels/{all-tron,recap-lab,throughcut}/publishing/reconciliation-2026-11-22.md; warriors-at-war/publishing/appeal-draft-2026-10-26.md; PRO OS/reviews/2026-11-22-revival.md fourth and fifth passes.
