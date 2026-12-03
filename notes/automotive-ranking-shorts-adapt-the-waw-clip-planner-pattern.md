---
title: Automotive ranking Shorts adapt the WAW Clip Planner pattern for pure acoustic selection
tags: all-tron, shorts, ranking, clip-planner, automotive, audio
project: all-tron
agent: gemini
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

Automotive ranking Shorts (modeled on ExhaustNation's 1.2M-2.4M view formula) require zero voiceover, zero intrusive music, and unclipped external microphone source audio (e.g. NM2255, 19Bozzy92, AutoTopNL).
Porting the Warriors at War (WAW) Clip Planner system to car rankings enables:
1. Candidate source screening through a static HTML viewer (candidates.html) with direct links, verified runtimes, and engine specs (displacement, redline RPM).
2. Dual-slider interactive in/out timecode scrubbing (clip-planner.html) served via local Python HTTP server on port 8766.
3. Section-only extraction (fetch-selected-sections.py) with 1.5-second padding handles via Clipinn's download_section helper, bypassing multi-gigabyte source downloads.
4. On-screen animated leaderboard overlays (Countdown Rail, Hero Number, Telemetry Scoreboard, Top HUD Ticker) rendered via Remotion to fit YouTube Shorts 9:16 vertical safe zones.
