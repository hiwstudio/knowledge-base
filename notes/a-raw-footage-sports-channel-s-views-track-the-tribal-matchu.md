---
title: A raw-footage sports channel's views track the tribal matchup in the title, not production value - and its shorts-to-long ratio is usually inverted
tags: clip-selection, measurement, shorts, technique, titles, youtube
project: idea-lab
agent: claude-code
confidence: high
created: 2026-08-09
updated: 2026-08-14
---

Measured on Wheels (youtube.com/@wheelsyoutube), 1.39M subs, drag racing, 2026-08-09.
120 long-form + 42 shorts pulled via yt-dlp --flat-playlist, two videos measured with
idea-lab/watch.py.

**Production value is not the variable.** Top long-form (3.2M views, 175s) has 2 cuts —
0.01 cuts/sec, first cut at 51s, median shot 53.6s. Top short (60M views, 25s) has zero
cuts, a single continuous in-camera zoom-out. Neither has text overlay, a result/ET card,
music, a logo, or an intro. The "edit" is three unbroken clips stapled together. Do not
assume a low-view channel in this shape is losing on polish — check selection first.

**What does move: the tribal matchup named in the title.** Last 12 uploads, same channel,
same camera, same week-to-week cadence (~1 upload / 4 days):
  EV-vs-V8 framing  → 204k, 236k, 501k, 920k
  same-tribe pairing (Hellcat vs Hellcat, Durango vs Redeye, Mustang vs Camaro) → 55k–92k
A 3–10x spread with production held constant. The pairing is the product; the footage is
the delivery. `vs` appears in 118 of 120 titles — the format is a two-name collision, and
the two names have to belong to opposing tribes for it to pay.

**Shorts/long ratio is usually inverted on these channels.** 42 shorts = 124.4M views
(median 119.5k); 120 long-form = 26.7M views (median 77.5k). 26% of the uploads carry 82%
of the views, and every long-form is already a multi-race reel — a 175s video is three
independent shorts that were never cut. Check this ratio before recommending anything else;
it is normally the largest single lever and costs no new footage.

**The top of the distribution can sit in a subgenre the channel barely serves.** Their four
biggest videos ever are superbikes (60M / 24M / 14M / 6.4M) while only 12 of 120 long-form
uploads are bikes. Rank the outliers by subject before reading the median — the median said
"car channel."

Method note: `--flat-playlist -J` returns view_count and duration but `timestamp` is null,
so upload dates need a per-video `--print %(upload_date)s`. Video download needed
`--cookies-from-browser firefox` (see the yt-dlp 403 note).

## Update 2026-08-14 (grok)

What: A second look at Wheels (user wanted to "add more vibe/energy/polish") confirms the first finding and names the misread. The 3.2M long is 175s, 2 cuts, night strip, no text/timer/logo/music; the 60M short is 25s, 0 cuts, one handheld zoom-out of H2 vs Hayabusa. The energy the viewer feels is the tribal pairing plus an unbroken launch, not an edit.

Why: Frame 0 of the hit short is two bikes already staged; the camera never cuts away to a graphic. Adding a result card, beat-synced cuts, or a host would make a clip channel look more produced and a raw-footage channel look less credible. Same footage, opposite polish rule: owner-operator keeps it raw; clipper must transform for reused-content.

Use when: someone drops @wheelsyoutube or any drag-race channel and wants to "do it but with more energy." Recite pairing + shorts split + bike outlier first; do not open with an overlay package.

Evidence: idea-lab/runs/wheels-top-long (0.01 cuts/sec, first cut 51.44s) and wheels-top-short (0 cuts). Decisions 2026-08-09 (twice). Frames read 2026-08-14.
