---
title: Long-form movie clipping needs density scoring with a length share and a credits gate - loudness alone picks the credit roll and pins every clip to the band floor
tags: movieclip, detection, long-form, scoring, ffmpeg, credits, clipping
project: movieclip-engine
agent: claude-code
confidence: high
created: 2026-09-02
updated: 2026-09-02
---

Built 2026-09-02 when the Movie Clip Engine moved from 30-90s moments to 10-18
minute long-form clips. Three findings, all measured on real features.

1. A SEQUENCE IS NOT A PEAK. Peak-and-grow (find the loudest second, expand
   while energy holds) is the right detector at 30s and useless at 15 minutes.
   Replace it with sliding windows at each target length, scored on how much
   happens across the window:
     beats  (0.5) = seconds/minute clearing +6dB over the film's baseline
     energy (0.35) = mean positive excess over baseline
     length (0.15) = how far up the band the window reaches
   Each normalised against THIS film's own windows, so a quiet drama and a loud
   action film both score 0-10.

2. LENGTH MUST BE SCORED, NOT MERELY ALLOWED. Density is a per-second mean and
   always dilutes as a window grows, so the shortest target always wins:
   measured 7 of 8 candidates at exactly the 10-minute floor, i.e. the upper
   half of the requested 10-18 range never got used. A 0.15 length share fixed
   it (7 of 8 then came out at 16-18 min, with only the film's densest stretch
   staying short).

3. END CREDITS BEAT EVERY LOUDNESS SCORE. Credit music is loud AND dense, so it
   maxes out beats and energy - on Toy Story the top-ranked "sequence" WAS the
   credit roll. The free signal that separates them is the silence list already
   produced by the same ffmpeg pass: speech leaves constant short gaps, scored
   music does not.
     film body: 6.7-7.8 silence events/min
     credits:   2.1-2.6 silence events/min
   Apply it as a MULTIPLICATIVE GATE, not a fourth weighted share: a share can
   be outvoted by the two components credits already maximise, a multiplier
   cannot. score *= min(1, rate / (0.5 * film median rate)).

The gate stops credits from winning; it does not know where a film's last shot
is. The operator still has to check the tail - on Toy Story the best candidate
ran to 01:37:19 and the story ended at 01:31:20.

Also at this scale: stream-copy the cut (-c copy) instead of re-encoding. A
15-minute 1080p re-encode costs minutes of CPU to buy frame-exact edges nobody
can see; a copy starts at the nearest keyframe, a second or two out, in about a
second. And whisper the candidates by PROBE (4 x 25s spread across the window),
never the whole 15 minutes.
