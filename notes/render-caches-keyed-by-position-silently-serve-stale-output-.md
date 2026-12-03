---
title: Render caches keyed by position silently serve stale output that passes every automated check
tags: caching, video-pipeline, debugging, ffmpeg
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

A build step that skips work when its output file already exists must name that
file by CONTENT, not by position/index/slot.

Concrete failure: `assembly/segments/<i:03d>_t400.mp4`, where i is the timeline
position, combined with `if out.exists(): return`. Re-sourcing scene 6 with real
footage did not change its position, so the previous render of that slot — a
grey "uncovered" placeholder — was reused. Two sibling caches in the same file
had it too (`base_<idx>.mp4`, `overlay_<scene_id>.mp4`).

Why it survived review: a stale render is INTERNALLY CONSISTENT. The export
manifest listed the new clips (it is generated from the timeline). Every QA
check passed (they read the render). Nothing in the system compares the two.
The only visible tell was final.mp4 having byte-identical SIZE to the previous
export after three scenes had changed.

Fix: filename = f"{i:03d}_{sha1(kind|asset_id|trim_in|dur_ms|w|h|fps)[:12]}.mp4",
plus prune files in the segment dir whose key is not in the current set (so
stale content-keys and older position-named files both disappear).

General rule for media pipelines: after any change that should alter output,
verify a FRAME from an affected region, never the manifest or the QA report:
    ffmpeg -v error -y -ss <t> -i out.mp4 -frames:v 1 frame.jpg
Same lesson had already bitten twice in this project via candidate staging
files and AI-task labels keyed by candidate index instead of video_id+window.
