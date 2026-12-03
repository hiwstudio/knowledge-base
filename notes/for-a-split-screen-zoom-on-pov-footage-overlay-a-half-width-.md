---
title: For a split-screen zoom on POV footage, overlay a half-width panel instead of cropping the main video into a half
tags: editing, split-screen, ffmpeg, car-channel, overlay, pov
project: idea-lab
agent: claude-code
confidence: high
created: 2026-09-01
updated: 2026-09-01
---

Two ways to build a "main video left, zoomed detail right" split. The obvious one is wrong.

WRONG (first attempt, rejected by operator): crop the main video to 960x1080 and hstack it
with the zoom panel. This resizes/crops the hero footage - you lose the sides of the frame,
and the subject geometry shifts when the split ends.

RIGHT: leave the main video full-frame 1920x1080 and OVERLAY a 960x1080 panel at x=960,y=0.
It reads as a 50/50 split, but nothing about the main video is touched - the left "half" is
simply the left half of the untouched frame. Works because in cockpit POV the driver and
steering already sit on the left, so the covered right half was empty dashboard.

  [0:v]split=2[base][z];
  [z]crop=W:H:X:Y,scale=960:1080,setsar=1[pip];
  [base]setsar=1[b];
  [b][pip]overlay=x=960:y=0:enable='between(t,3,9)'[out]

Crop the source region at the PANEL's aspect (960:1080 = 0.889) so scale fills it with no
letterbox bars. A floating bordered box was also tried and the operator preferred the
full-height half.

SIZING THE CROP ON HANDHELD FOOTAGE: a "fixed" dash cam still drifts hard - the gauge moved
~300px horizontally over 6s here. Calibrating the crop on one frame FAILS at other
timestamps (calibrated at t=51, gauge was out of frame at t=29). Measure the drift first:
sample 1 frame/sec across the window, tile them with xstack into one contact sheet, read the
subject position in each cell, then size the crop to contain the full range plus margin.
Cheap: one image read instead of N.
