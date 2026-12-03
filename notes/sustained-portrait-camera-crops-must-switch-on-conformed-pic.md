---
title: Sustained portrait camera crops must switch on conformed picture frames
tags: cutlab, crop, shorts, timebase, qc
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: Detect camera switches again on the final frame-conformed source pieces before assigning sustained portrait crops.
Why: Original HLS clocks, trim offsets and frame conversion can move the first frame of the next camera relative to an earlier timestamp estimate; the wrong crop can briefly cut off the new speaker.
Use when: Turning selected podcast ranges into portrait Shorts with separate framing for each original camera.
Method: Identify the first new-camera frame in the conformed asset, align crop changes to that frame, and inspect both adjacent frames in the encoded export and the live editor. Chapter markers are semantic and must not control picture boundaries.
Evidence: Throughcut Tyson definition-discipline production-2026-10-10: picture-02 first Joe frame at 6.200s, while an earlier crop boundary used 6.267s. The fix changes timeline 20.367s to 20.300s, with original audio untouched; qa/camera-cut-fix.json and review frames at 20.300/20.333s record the check.
