---
title: Silero VAD can reject an entire audio file - always retry whisper with vad_filter off when it returns zero segments
tags: whisper, vad, clipinn, clipable, bugfix
project: clipinn
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25 wiring clipinn into ClipAble.

`model.transcribe(audio, word_timestamps=True, vad_filter=True)` returned ZERO segments
on a 213s music-heavy source. The same file with `vad_filter=False` transcribed cleanly:
29 segments, 348 words. Silero VAD classified the whole thing as non-speech.

The failure did not look like a VAD problem. clipinn built an empty Timing Map, and the
schema validator raised:

    ValueError: invalid timing map: needs words or segments layer

...at stage_probe, three layers away from the actual cause. Cost several minutes of
looking at the wrong thing (captions fetch, audio download, whisper device=auto).

Fix, in `clipinn/timing.py::from_whisper` - transcribe with VAD, and if it yields no
segments, transcribe again with VAD off. Losing the entire source is strictly worse than
transcribing some silence.

Generalize: any VAD/filter/heuristic that can return an empty result needs an
unfiltered retry, not just an error message. A filter that silently removes 100% of the
input is indistinguishable from a broken decoder, and the error surfaces at the
validator rather than at the filter.

Related: the older note about whisper device=auto hanging without an NVIDIA driver is a
DIFFERENT failure - that one hangs, this one returns fast and empty. device=auto worked
fine on this machine in this run.
