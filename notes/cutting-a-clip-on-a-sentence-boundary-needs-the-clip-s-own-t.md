---
title: Cutting a clip on a sentence boundary needs the clip's own transcript, a preference ladder rather than a punctuation gate, and a guard for ffmpeg overshooting -t by ~80ms
tags: clip-boundary, whisper, ffmpeg, shorts, render, bugfix, measurement
project: recap-lab
agent: claude-code
confidence: high
created: 2026-08-12
updated: 2026-08-12
---

﻿Recap Lab engine, 2026-08-10. Took four rounds to get right; each round I was confident and wrong.

THE MEASUREMENT WAS THE BUG FIRST. I reported "3 of 8 clips cut mid-sentence" by checking whether
the last burned-in caption card ended with . ! or ?. That is not the question. Whisper leaves the
FINAL segment unpunctuated whenever the media stops there, so a perfectly clean clip reads as
broken and a broken one can read as clean. The real test is whether an utterance STRADDLES the cut:

  straddle = any(seg.start < clip_end - tol and seg.end > clip_end + tol)

Note both sides need the tolerance. Writing it as `seg.start < end - tol < seg.end` flags a clean
cut that lands just past a segment's end. With the correct check the true figure was 11 of 11, not
3 of 8 - every clip in that batch cut through live speech.

FOUR INDEPENDENT CAUSES, all needed:

1. Two transcripts disagree. Clips are cut at the SOURCE timing map's boundary, but the renderer
   re-transcribes each segment with its own whisper pass. The two do not agree on where a sentence
   ends, so the cut lands mid-utterance even when the source map says it is clean. Fix: re-decide
   the boundary against the clip's OWN transcript at render time.

2. A segment end is NOT a sentence end. Whisper splits long utterances mid-word - real example,
   consecutive segments ending "...instead of getting fu" then "shelter. But I'm going to...".
   Running on to "the next segment end" stops inside a word. Prefer the next segment whose text
   actually terminates in . ! or ?. The same applies to pulling BACK: backing up to the straddled
   segment's START lands mid-word when the preceding segment also ends mid-word.

3. But do not make punctuation a GATE. When whisper produces no punctuation nearby, refusing to
   extend cuts at the original point - mid-word. That regression took the batch from 2 bad endings
   to 4. It must be a preference ladder:
     next punctuated segment end  ->  end of the utterance in progress  ->  report NO CLEAN BOUNDARY
   The third rung must say so loudly rather than logging "cut as planned".

4. ffmpeg does not stop where -t says. Measured ~80ms long on 59.94fps sources. An end correctly
   clamped to the next utterance's start still landed INSIDE it. Needs an explicit guard
   (0.14s here) subtracted when clamping to a following boundary.

Also: the tail beat itself creates the problem it solves. Extending to a sentence end and then
adding a 0.45s beat pushes the cut into the next sentence when that sentence starts sooner than
0.45s later. Clamp the tail to the next segment start minus the guard, and never return less than
the base end.

GENERAL LESSONS
- When a quality complaint is about audio, measure the AUDIO. A proxy signal (punctuation) that
  correlates with the thing you care about will under-report and mis-attribute.
- Whisper-sourced timing maps behave differently from YouTube auto-caption maps here. The URL
  sources stayed 6/6 clean through every round; only the local-file project regressed. Test both.
- Preference ladders beat gates whenever the preferred signal is sometimes absent from the data.

Path: channel/channels/recap-lab/engine/render.py (natural_end, _next_sentence_end,
_prev_sentence_end, _with_tail) + selftest test_clip_end
