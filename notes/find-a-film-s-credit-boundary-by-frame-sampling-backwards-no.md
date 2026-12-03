---
title: Find a film's credit boundary by frame-sampling backwards, not from the silence curve - credits music with gaps reads as scene, and a candidate can run 100s into the roll
tags: credits, ffmpeg, long-form, method, movieclip, qa
project: movieclip-engine
agent: claude-code
confidence: high
created: 2026-09-06
updated: 2026-09-07
---

Measured 2026-09-06 on Ready or Not (95 min, 4K) while cutting long-form clips.

The breath gate (silence events/min) stops a credit roll from WINNING a
ranking, but it does not tell you where the roll starts, and it can be fooled
in the other direction too: this film's credit music carried enough gaps that
cand_05's window ran ~160s into the roll while still scoring 6.02.

The silence curve suggested the story ended at 5567s (a 145s no-silence run
starting there looked like the credit music). Frame sampling showed credits
already rolling at 5500, at 5470, and black at 5450. The real last story frame
was ~5443 - 124 SECONDS earlier than the silence curve implied.

Method that actually works, ~6 ffmpeg stills, seconds each:
  1. sample near the end (duration - 200s), see if it is credits
  2. bisect backwards until you find the last frame with picture
  3. confirm the shot before it is a real closing image, not a mid-scene frame
Cut there. On Ready or Not that put the finale's out on Grace bloodied on the
steps with the house burning - the film's actual closing image.

Same pass, second finding: a 4K source stream-copies to ~120MB per minute, so a
15-minute clip is ~1.8GB. Added `--height 1080` to movieclip, which implies
--reencode and adds scale=-2:1080. Same two clips came out 256MB and 528MB.
Re-encoding also makes the edges frame-exact, which is what let the 15.2-minute
finale land on an exact fade-to-black at its start.

Related: [[long-form-movie-clipping-needs-density-scoring-with-a-length]]

## Update 2026-09-07 (claude-code)

Measured on Ready or Not (2026-09-06) and Masters of the Universe (2026-09-07)
while cutting long-form clips.

The breath gate (silence events/min) stops a credit roll from WINNING a
ranking, but it does not tell you where the roll starts, and it can be fooled
in the other direction: Ready or Not's credit music carried enough gaps that a
candidate ran ~160s into the roll while still scoring 6.02. On Masters of the
Universe the top-ranked finale candidate ran 425s into the end credits.

The silence curve is not the answer. On Ready or Not it implied the story ended
at 5567s; frame sampling showed credits already rolling at 5500, at 5470, black
at 5450, and the real last story frame at ~5443 - 124 SECONDS earlier.

Method that works, ~6 ffmpeg stills, seconds each:
  1. sample near the end (duration - 200s), see if it is credits
  2. bisect backwards until you find the last frame with picture
  3. confirm the shot before it is a real closing image, not a mid-scene frame

TWO TRAPS at step 2, both seen on Masters of the Universe:

a) MAIN-ON-END ART. Modern credits often run illustrated panels with the credit
   text laid over them. "Has picture" is therefore NOT the test - one sampled
   frame was a full painted tableau with no text visible at all, 160s inside
   the credit sequence. Test for credit TEXT across several samples, and treat
   an art panel as credits unless the surrounding frames are live scene.

b) EPILOGUE AND STINGER. The story can resume after what looks like an ending.
   This film ran: climax -> "SIX MONTHS LATER" title card -> epilogue scene ->
   Snake Mountain stinger -> credits. Cutting at the climax would have dropped
   two real scenes; cutting at the candidate's end would have included seven
   minutes of credits. A title card is a gift - it is an unambiguous act break
   to cut on.

Also: a stream copy extends the out-point to the next keyframe, so a clip can
finish a few seconds past its requested end (604s against a 600s cap here).
Harmless at this length, but the band is enforced on the REQUESTED window, not
the delivered file - do not treat the file's duration as a band violation.

Related: [[long-form-movie-clipping-needs-density-scoring-with-a-length]]
