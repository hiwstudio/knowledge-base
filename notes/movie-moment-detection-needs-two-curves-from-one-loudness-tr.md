---
title: Movie moment detection needs two curves from one loudness track: rank picks the peak, level decides the length
tags: movieclip, detection, ffmpeg, audio, engines, clipping
project: movieclip-engine
agent: claude-code
confidence: high
created: 2026-09-02
updated: 2026-09-02
---

Built 2026-09-02 for the Movie Clip Engine (content/creathor/movieclip-engine).

A movie has no captions and its best moments are not in its words, so detection
reads the sound. One audio-only ffmpeg pass gives BOTH signals needed, for a
124-min feature in ~1 minute with zero video decoding:

  -af "aresample=8000,asetnsamples=n=8000,astats=metadata=1:reset=1,
       ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-,
       silencedetect=n=-32dB:d=0.5"

asetnsamples=8000 at 8kHz makes each audio frame exactly 1 second, so
astats+ametadata prints one RMS value per second (7426 lines for 2h) instead of
one per 1024-sample frame. silencedetect rides the same pass on stderr.

THE LESSON: do not score peaks and grow windows with the same curve.
  level = smoothed dB above the film's own median  (sustained energy)
  rank  = level + 0.5 * max(0, level - median of previous 30s)  (quiet->bang)
Rank is what makes one moment more interesting than another, but it spikes at
the ONSET of the loud stretch. Growing a window against rank cut every moment
off at its own opening: measured on a real feature, every one of 14 candidates
came out at the 20s floor. Growing against level gave 30-89s windows on the
same peaks.

Second measured number: growth threshold. "Energy holds within N dB of its
peak" with N=6 gave 6-24s windows (a shout is brief); N=12 tracks the scene
around it. 12 is the default.

Boundaries: snap start to a silence END and end to a silence START, both within
4s. A clip then never opens or closes mid-line, without any transcript.

Scene-cut detection (recap-engine/engine/scenes.py) is the expensive part - it
decodes every frame - so it is opt-in (--scenes). The operator judges the
picture from 6 extracted frames per candidate instead.
