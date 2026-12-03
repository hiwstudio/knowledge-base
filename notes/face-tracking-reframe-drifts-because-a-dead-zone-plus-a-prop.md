---
title: Face-tracking reframe drifts because a dead zone plus a proportional controller can never close the last 5 percent - fix with asymmetric glide/snap, profile cascades and loss-aware re-lock
tags: reframe, face-tracking, opencv, ffmpeg, shorts, clipping, bugfix, technique
project: recap-lab
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

﻿Found and fixed 2026-08-10 while building the Recap Lab engine. The SAME bug is still live in
clipinn/clipinn/styles.py `_face` and in Viral Clip Engine's ported copy - port the fix if either
is ever used for face-style output.

Symptom the user reported: "the face style drifts out of the character a lot... it doesn't
station on the character." Competitors' crops also come off the subject, but snap back immediately.

Measured on an identical synthetic 1000px subject jump, 1920px-wide source:
  OLD (clipinn params: alpha 0.25, dead zone 0.05*W, 0.5s sampling, 1.0s keyframes)
      within 100px at 4.50s, NEVER settled within 30px
  NEW within 100px at 1.00s, settled within 30px at 2.25s

The "never settled" is the most important number and it is not a tuning miss, it is structural:

  cam = pts[0][1]
  for t, cx in pts:
      if abs(cx - cam) > dead * width:   # dead = 0.05
          cam += alpha * (cx - cam)      # alpha = 0.25

Once the camera gets inside 5% of frame width it STOPS MOVING ENTIRELY. So the resting state is
permanently up to 96px off-centre on a 1920 source, on every clip, forever. A dead zone plus a
proportional controller means the controller can never close the last 5%.

Four independent causes, all needed:

1. Frontal-only Haar cascade (haarcascade_frontalface_default). Outdoor subjects wear caps and
   sunglasses and turn in profile constantly -> huge miss rate.
   FIX: frontal, then profile, then profile on a MIRRORED frame (OpenCV only ships a left-facing
   profile cascade), plus equalizeHist which matters a lot in flat snow light.

2. One symmetric smoothing rate. alpha 0.25 at 0.5s sampling closes 90% of a gap in ~8 samples = 4s.
   FIX: asymmetric response. GLIDE_ALPHA 0.18 when the error is small (calm following), SNAP_ALPHA
   0.62 when error > 9% of width (re-lock). This reproduces what the competitor channels actually
   do - the crop does leave the subject, and returns in well under a second.

3. The dead zone (see above). FIX: cut to 1.5% of width, i.e. genuine jitter only.

4. On a detection miss the old code reuses last_cx forever, so one bad stretch strands the camera.
   FIX: hold position for up to ~1.5s of occlusion (steady frame, correct), then STOP emitting
   positions, and hard-cut to the subject on re-acquisition rather than gliding across the frame.

Two more that matter: sample at 0.25s not 0.5s, keyframe at 0.4s not 1.0s; and when several faces
are detected, pick by area/(1+distance-from-current-camera)^2, not by area alone - picking the
largest alone makes the camera jump to a bystander or a false positive, which reads as the same
drift.

Method note worth reusing: keep the smoothing a PURE function of a [(t, cx, found)] list. The bug
was entirely in the smoother, so it is testable with synthetic tracks - no video, no OpenCV, no
network. Assertions that caught real regressions: re-lock within 1.0s; a 40px wobble must not
produce a >20px lurch; a 2-sample occlusion must not move the camera; a long loss must stop
emitting samples and then snap.

Path: channel/channels/recap-lab/engine/reframe.py (+ selftest.py test_reframe)
