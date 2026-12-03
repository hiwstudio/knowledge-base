---
title: Long-form podcast clipping works multi-source, but the working unit is a themed assembly on a story subject - raw excerpts and informational subjects both die
tags: clipping, technique, youtube, long-form, niche-selection, packaging
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25 in idea-lab while judging "one channel that clips 15-25 min segments
from many Rogan-style podcasts, not just Rogan".

Two channels, same nominal format, 24x apart on median views:

  @jr86vn26   13 podcast clips   median   5,800   15.6m   raw single excerpt
  @JokeWRLD  567 videos          median 141,000   16.0m   themed assembly, max 11M

JokeWRLD settles the multi-source question: Theo Von, Shane Gillis, Rogan and Bad Friends
all live on one channel at 141k median. Mixing sources does not dilute - which follows from
the subject-loyal predictor, since the feed is pushing the content, not the channel.

What separates them is the UNIT, not the source count. Every JokeWRLD winner is
person + promise assembled from many clips ("Try Not To Laugh - Theo Von" 11M,
"Best of Shane Gillis as Donald Trump" 10M). @jr86vn26 uploads one uncut segment and
gets 5.8k, with 8 of its 13 clips under 500 views.

Second split, within @jr86vn26 itself, confirms the subject-loyal note from the other
direction. Its hits are story, outrage and combat:
  MrBallen near-death story          292,000
  California tire ban / Steve Hilton  72,000
  get back with your ex / Williamson  52,000
  Gaethje beats Topuria               36,000
Its flops are the informational ones:
  medieval Catholic alien-abduction theory   111
  Matthew 18 forgiveness theology            167
  turtle rediscovered after 50 years         245
This matches the 3,002-channel audit: 0 breakouts across 115 AI clip channels.

So when someone proposes a podcast clip channel "about information and technology",
the format is fine and the subject is the thing that kills it.

Caveat on revenue: this is a 16:9 long-form surface ($3-10 RPM), which is the good one,
and exactly what YouTube's reused-content review denies. Permission does not satisfy that
gate and a failure suspends the whole channel. A themed assembly is more defensible than
a raw re-cut; neither is safe.

Method: yt-dlp --flat-playlist --dump-json on the channel /videos and on ytsearch25 for
clip-format queries. Screenshots of a channel's "Latest" tab show only the winners -
@jr86vn26 looked like a 72k-median breakout until the full 43-video pull showed 5.8k
and a repurposed Russian war-news back catalogue.
