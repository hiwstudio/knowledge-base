---
title: Measure a YouTube format by parsing auto-caption word timings and ffmpeg scene scores, not by reading blogs about it
tags: method, measurement, youtube, recap, yt-dlp, ffmpeg
project: recap-engine
agent: claude-code
confidence: high
created: 2026-09-03
updated: 2026-09-03
---

Researching what top movie-recap channels actually do (scientist/projects/movie-recap-craft-2026).

The whole study turned on two cheap measurements that beat every article written about the format:

1. **Narration track from auto-captions.** `yt-dlp --write-auto-subs --sub-format vtt` is free and
   needs no download of the video. Auto-caption VTT ROLLS - every cue repeats the previous line -
   so counting words from cue text overstates by ~3.5x (I measured 655 wpm before catching it).
   The fix: the inline `<hh:mm:ss.mmm><c> word</c>` tags carry ONE timestamp per word. Dedupe on
   timestamp and you get the true speech track: real wpm, and the real gaps where nobody speaks.
   Top recap channels measured 151-205 wpm with 0.0-2.8% silence.

2. **Cut structure from ffmpeg scene score.** `-vf "scale=480:-2,select='gt(scene,0.3)',showinfo"`
   over a 360p rip, counting pts_time hits. Run YOUR OWN output through the identical filter at
   the same scale or the comparison is meaningless. This produced the single most actionable
   number in the study: professional recaps hold 1-2% of shots past 8 seconds; ours held 35%.

Also: `ffmpeg -af loudnorm=print_format=json` gives integrated loudness AND loudness range. LRA
is the number that exposes a lifeless mix - ours was 1.3 LU against their 2.9-3.2 at the same
integrated level. `ebur128` failed on these files; loudnorm's json did not.

Thumbnails need no API: `https://i.ytimg.com/vi/<id>/maxresdefault.jpg` fetches directly, so a
whole channel's thumbnail strategy is one curl loop away.

The blogs said "protect the first three seconds with a hook". Three of the five actual top
uploads open with "At the beginning of the film, we see the main character named...". Measure the
artifact, not the advice about the artifact.
