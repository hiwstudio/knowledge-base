---
title: Always dry-run a script-to-TTS parser and read the extracted blocks before spending credits - editor directions become spoken words
tags: tts, voiceover, going-concern, fish-audio, piper, method, qa
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Building the Going Concern VO pipeline (2026-08-25). A --dry-run that prints every extracted
block, run BEFORE any API call, caught four defects that would each have shipped as audio.

What leaked into "narration" on the first parse of a shooting script:
  1. [hold, silence, 3 seconds]        -> would have been READ ALOUD
  2. [end card, 4 seconds, no voice]   -> read aloud
  3. "No subscribe request. No outro card. No music sting." -> an unbracketed editor
     direction, indistinguishable from narration by shape. Fixed in the SCRIPT, not the
     parser: directions must be bracketed to be machine-separable.
  4. WORST: splitting the body on the section heading "## 1 - COLD OPEN" left the REMAINDER
     of that heading line ("- 0:00-0:32 - NO NARRATION") as the first spoken block. The
     cold open is supposed to be silent. Always drop to the next newline after splitting
     on a heading.

Rules:
- Any line that is ENTIRELY a bracketed direction is a gap, never narration - match a
  generic ^[...]$ rather than listing [beat]/[visual] individually.
- Strip inline bracketed spans from surviving narration lines.
- Flush the buffer on blank lines: one TTS call per paragraph restores inter-paragraph
  pauses and keeps requests short.
- Guard 0-second gaps: ffmpeg cannot create a zero-length file and ffprobe then fails.

Piper (local fallback) gotchas on Windows:
- Reads a LINE from stdin: without a trailing newline it exits 1.
- subprocess must pass encoding="utf-8"; the cp1252 default mangles en/em dashes, piper
  then receives nothing and dies with "wave.Error: # channels not specified".
- Normalise dashes to commas before TTS - they read badly and encode badly.

Piper speaks ~190 wpm vs the 145 wpm a profile may specify, so a scratch track runs SHORT
(10.5 min here vs ~12.6 expected on the real voice). Treat scratch timing maps as
provisional - absolute cue times shift when the real voice is dropped in.

Provider state found this session: Fish Audio returned HTTP 402 "Insufficient API credit"
(API credit is billed separately from platform credit, at fish.audio/app/developers).
ElevenLabs free tier had 6 characters left of 10,000. Check quota BEFORE building a
generation run - both are one cheap GET (/v1/user/subscription for ElevenLabs).

Related: [[script-length-must-be-measured-with-a-word-count-script-neve]]
