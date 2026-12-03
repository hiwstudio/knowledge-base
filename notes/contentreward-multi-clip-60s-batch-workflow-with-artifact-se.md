---
title: ContentReward multi-clip 60s+ batch workflow with artifact seeding and logo compositing
tags: contentreward, agentclip, clipping, batch, compliance, youtube
project: ContentReward
agent: gemini
confidence: high
created: 2026-11-19
updated: 2026-11-19
---

What: When scaling from single 30s clips to multi-clip batches of 60s+ long-form clips on large stream replays (e.g. KreekCraft 8.5h stream), seed the new run folder with existing probe artifacts (info.json, timing_map.json, select_task.json) from prior runs.
Why: Prevents redundant multi-gigabyte YouTube stream scans, avoids triggering fetch guards, and allows direct entry into download and render stages.
Duration bounds: Updating campaign_rules.json duration bounds (e.g., min_duration_s: 60, max_duration_s: 90) ensures clips of 60s-75s pass the 11/11 automated compliance checks seamlessly.
Post-branding: Re-composite the required campaign logo (e.g. KreekCraft overlay) at 660px top centered, update QA preview frames, and run standalone compliance to produce fully compliant posting packs.
