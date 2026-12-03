---
title: Script length must be measured with a word-count script, never estimated - and a target band copied from research can be stricter than the research actually said
tags: scripting, going-concern, measurement, method, video-pipeline
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Writing the first Going Concern episode script (Juicero, 2026-08-23).

Two failures, both mine, both worth not repeating.

1. I stated the narration word count from feel, twice, and was wrong by ~2x both times.
   Claimed ~1,430 words -> actual 679. Claimed ~1,340 -> actual 830. A voiceover script's
   runtime is the ONLY thing that decides whether an episode fits its format, so it must be
   counted by a script, not eyeballed:

     strip [visual:...] and [beat] blocks, drop markdown lines (# > ` - |),
     sum len(line.split()) over what remains, divide by the profile's wpm,
     add the SUM OF THE SPECIFIED ARTIFACT WINDOWS (not a guessed blanket figure).

   Estimating artifact playtime as one round number was also wrong - adding up the actual
   per-scene windows gave 3:40, not the 4:30 I had assumed.

2. I had been enforcing "13-20 min" as a hard band. Re-reading my own audit, the measured
   duration spread of the winning cohort (>=50k median views) was
   10, 11, 11, 13, 13, 13, 14, 15, 16, 16, 16, 17, 18, 18, 19, 20, 20, 21, 21, 22, 23, 26, 28, 37, 45, 64.
   Winners exist at 10 and 11 minutes. The TIGHT CLUSTER is 13-22; I had compressed
   "cluster" into "band" and made the floor sound harder than the evidence supported, then
   nearly padded a script to satisfy it.

   When a spec number starts forcing content decisions, go back to the source table and
   check whether the spec is what the data said or what you summarised the data into.

Fix for length shortfalls: add a VERIFIED thread, never words. The Juicero script went from
9 min to 12 min on three sourced additions (the Keurig 2.0 DRM precedent, the Oct 2016
CEO change to a Coca-Cola executive, the June 2017 layoffs), not on adjectives.

Related: [[an-archive-clip-that-passes-ffprobe-can-still-be-a-phone-rec]]
