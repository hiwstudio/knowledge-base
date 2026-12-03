---
title: All Tron Ranked picks files carry wrong source credits, so look each credit up from the clip's real URL instead of trusting the field
tags: all-tron, ranked, shorts, credits, accuracy, youtube-api
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

﻿What: The picks files in production/all-tron-ranked/pilot-*/ carry a source_attribution field that is wrong or blank on 14 of 44 ranks across the eight published Ranked Shorts (all of pilots 01 and 06, parts of 02, 03, 04). Pilot 006 held candidate-stage placeholders (@Gumbal, @AutoTopNL, @SupercarDriver) for footage that was really by NM2255, MattyB727, grandeurautomobile and TFJJ. On picture, four credits in pilots 02 and 03 said NM2255 for footage by misterfoxy007, cvdzijden, 19bozzy92 and Top Gear.
Why: credits were typed into each pilot's overlay source (Root.tsx) from memory or a default, and the picks file was never reconciled with the clips actually downloaded.
Use when: producing or auditing a Ranked Short. Derive "via @handle" from the clip's real URL through the public API (videos.list then channels.list customUrl), and confirm against asset-manifest.json, which lists the URLs actually downloaded. templates/ranking-layout-v2-hud/hud.py does this by default. Compare source video titles with the car label as well; they exposed the 812 GTS labelled as a Competizione.
Evidence: 2026-11-22 audit in channels/all-tron/publishing/ranked-accuracy-audit-2026-11-22.md.
