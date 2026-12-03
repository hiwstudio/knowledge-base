---
title: alimiter auto-levels back to 0 dBFS unless level=disabled, and single-pass loudnorm lands ~2 LU off - a loudness gate needs two-pass plus that flag
tags: ffmpeg, audio, loudness, mastering, going-concern, qa, measurement
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25 mastering the Going Concern Juicero assembly to the hub's
-14 LUFS / -1 dBTP gate. Three findings, each of which silently defeated the gate.

1. alimiter's `level` option DEFAULTS TO ENABLED, and it auto-levels the output back up to
   near 0 dBFS AFTER limiting - undoing the ceiling you just set.
   Measured: loudnorm=...,alimiter=limit=0.767 (a -2.3 dBFS ceiling) produced a WAV whose
   max_volume was 0.0 dB. Lowering the limit made true peak WORSE, which is the tell.
   Always write alimiter=limit=X:level=disabled.

2. The overshoot was NOT the AAC encode. I assumed it was (the existing KB note about
   mastering through WAV before AAC primed me for that) and lowered the ceiling twice
   before measuring the WAV itself. Measure the intermediate before blaming the encoder.

3. Single-pass loudnorm is ~2 LU inaccurate. Target I=-14 produced -15.9 LUFS.
   Two-pass fixes most of it:
     pass 1: -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
             (parse the LAST {...} out of stderr)
     pass 2: loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..
             :measured_thresh=..:offset=<target_offset>:linear=true
   -> -15.0 LUFS / -1.3 dBTP. The residual ~1 LU is loudnorm backing off linear gain to
   respect the TP ceiling; both misses are on the SAFE side (quieter, lower peak).

Also from the same QA pass, on blackdetect/freezedetect false positives:
- A near-black title card (#101317 ground, light text) trips blackdetect at pix_th=0.10.
  Drop to pix_th=0.02 to separate true black from a dark card, or exclude card ranges.
- A deliberate slow Ken Burns push (~0.04%/frame) trips freezedetect at n=-60dB because the
  frame-to-frame delta is sub-threshold. Confirm with an actual frame hash at two
  timestamps before "fixing" a still that is already moving.
- A REAL defect the same pass caught: the source clip's own black tail. Bloomberg's clip
  goes black at 56.222s; a freeze-pad past that clones a BLACK frame. Measure where each
  source goes black and cap in-point + duration against it.

Related: [[master-remotion-shorts-through-wav-loudnorm-plus-limiter-bef]]
