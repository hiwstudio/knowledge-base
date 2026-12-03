---
title: ffmpeg fails to configure a crop filter once a generated x-expression passes ~6000 chars - and the failure scales with tracking quality, not clip length
tags: ffmpeg, reframe, face-tracking, filter-graph, bugfix, shorts, limits
project: recap-lab
agent: claude-code
confidence: high
created: 2026-08-11
updated: 2026-08-11
---

﻿Hit 2026-08-10 in the Recap Lab engine. A face-following crop drives ffmpeg with
crop=x='<expr>' where the expression is a piecewise-linear interpolation over keyframes:

  (gte(t,0.0)*lt(t,0.5))*(700.5+(840.9-700.5)*(t-0.0)/0.5)+ ... one term per keyframe

ffmpeg parses that as ONE nested expression. Past roughly 100 terms / ~6000 characters it stops
being able to configure the filter at all:

  [Parsed_crop_0] Failed to configure input pad on Parsed_crop_0
  [fc#0] Error reinitializing filters!
  Task finished with error code: -22 (Invalid argument)

"Error reinitializing filters" is misleading - it reads like a mid-stream resolution change. It is
not. ffprobe confirmed every frame was 1920x1080, and the SAME command with a static x=600 crop
exited 0. The expression is the only variable.

The trap that made it hard to see: the failure scales with TRACKING QUALITY, not clip length alone.
Keyframe count = (detected path length) / keyframe interval. Clips with poor detection produce
short paths and few keyframes, so they render fine. A 51s clip tracked at 92% produced 104
keyframes and 6,144 characters and died, while 43s clips tracked at 26-32% had rendered fine all
week. Improving the detector is what surfaced the bug - the better the tracking got, the more
likely the render was to fail.

Fix, two levels, both needed:
1. Drop keyframes inside a STATIC run. A camera holding position was still emitting a keyframe
   every interval, each costing ~60 characters. Keep a point only if it or its successor moved at
   least STILL_PX (2px) from the previous kept point - i.e. the straight line between neighbours
   does not already pass through it.
2. Hard-cap the count (55 here). If still over after collinear thinning, increase the sampling
   interval by 1.5x and re-thin, bounded so it terminates.

A static camera now collapses to <=3 keyframes instead of one per interval.

Regression test needs no video: synthesise a sinusoidal path, assert len(keyframes) <= MAX and
len(expression) < 4000, assert a constant path collapses to <=3 points, and assert the kept points
still trace the original path within a tolerance so thinning cannot silently distort the move.

General rule: any generated ffmpeg filter expression that grows with input length needs a cap plus
a shape-preserving simplification, and the test must assert on the generated STRING SIZE, not just
on the values it produces.

Path: channel/channels/recap-lab/engine/reframe.py (keyframes) + selftest test_reframe
