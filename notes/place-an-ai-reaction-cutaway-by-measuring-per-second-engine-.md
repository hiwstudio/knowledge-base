---
title: Place an AI reaction cutaway by measuring per-second engine loudness, then cut back to a jumped speed readout
tags: editing, cutaway, car-channel, ffmpeg, pacing, idea-lab
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-09-01
updated: 2026-09-01
---

Finding the right insert point in POV car footage: don't eyeball it. Per-second RMS of the
source audio locates the real acceleration pulls, because engine noise tracks throttle.

  ffmpeg -i src.mp4 -af "aresample=48000,asetnsamples=48000,\
    astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=rms.txt" \
    -f null -

Parse pts_time + RMS_level, sort desc. On a 117s Ferrari 488 POV this surfaced two
sustained blocks (50-53s and 110-111s); frames confirmed 50-54s was a 110 -> 116 -> 148 km/h
pull on open road.

THE EDIT TRICK: put a SHORT (~3s) cutaway at the START of the pull, not over the whole
pull. The cutaway hides the climb, so cutting back lands on a much bigger number -
measured 120 km/h before the cut, 153 km/h on return. A 6.5s insert over the same window
swallows the payoff instead of setting it up.

Structure it as a picture-only swap so the source audio runs unbroken and total duration
is unchanged (verify: output duration must equal source duration to the millisecond).
Build with separate seeked inputs (-ss/-t per input) + concat; an in-filter
trim=start=N silently did NOT cut on this build and produced a too-long output.
