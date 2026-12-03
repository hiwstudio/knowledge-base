---
title: WAR RANKED approved editorial overrides preserve original phone picks in a hash-pinned sidecar
tags: waw, ranking, clip-planner, cutlab, timing, workflow
project: waw
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: After the owner approves a post-pick title or range change, keep the original phone submission unchanged and record an episode-local editorial sidecar with authorization and exact overrides.
Why: Clip Planner card names may remain stale after a supplied-source replacement; canonical selection history and the actual approved edit must stay distinguishable, not silently rewritten.
Use when: A WAR RANKED source replacement changes the fighter identities, or the owner authorizes shortening a locked range after footage inspection.
Evidence: Episode 006 rank 05 replaced Joanna/Esparza with Adesanya/Pereira 2. Owner approved Counter Knockouts retitle and rank 04 out-point 700s to 639s. Picks SHA256 remained 49890d0c5342dbcb8418477bc2691ce65f03725e80099e307188fe7e58e9e4a2; edit sidecar hash 2d02d56069a9d225972447d269b27f74820d9754847f5cb6e4828b9875f4b1ea, CutLab revision 11, 100000ms.
Mechanism: Assembly and mastering validate both picks and sidecar hashes and calculate each effective range within the original selected section; unmatched or stale revisions stop safely.
