---
title: Throughcut videos need full-story music and persistent speaker crops
tags: throughcut, cutlab, music, crop, workflow
project: throughcut
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

Throughcut owner requires a story-matched soundtrack across every video, not only the ending, and when requesting a close view means a sustained source crop rather than brief zoom-in/zoom-out pulses. For Goggins #1906, CutLab revision 19 applied the same manual crop x224 y20 w1472 h828 to all twelve 1920x1080 footage clips and reset the five temporary scale transforms. Exact hook, middle and end previews kept both speakers in frame. The full 14:37.2 score uses four shared-library cues tied to narrative turns: Quiet Weight 0-290s, Hidden Thread 290-530s, The Stakes Emerge 530-725s, A Way Forward 725-877.2s. Original music source LUFS were -22.34, -19.68, -21.87, and -17.71; editable CutLab gains -13, -17, -15 and -18 dB placed each bed around -35 to -37 LUFS beneath dialogue. Two-second crossfades join repeats within each authored cue stem; scene boundaries use short non-overlapping fades. CutLab EDL validated with zero warnings, full export completed, and AAC master measured -13.98 LUFS, -1.46 dBTP. The catalog tracks remain needs_review until listened to; use the owner review cut as the listening gate.
