---
title: An archive clip that passes ffprobe can still be a phone recording of a television - extract a frame and look at it before any artifact enters an edit
tags: sourcing, b-roll, qa, archive, yt-dlp, going-concern, measurement
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-23
updated: 2026-08-23
---

Verifying artifacts for the Going Concern channel (2026-08-23), sourcing four episodes.

A CNBC MoviePass interview (yt id LJtLxGIWqcg) downloaded cleanly: 1280x720, h264+opus,
correct 349s duration, valid container, correct subject and topic. Every automated check
passed.

Extracting one frame showed it was a PHONE RECORDING OF A TELEVISION - screen bezel in
frame, moire across the panel, off-angle framing, room glare. Unusable in a documentary
whose entire premise is being the primary record.

The official Fox Business upload of the same subject (ZTDKKZFJu6U) was clean broadcast
with the CEO lower-third intact - the artifact we actually wanted.

Rules that follow:
1. ffprobe validity is not quality. Duration + codec + resolution tell you the file is not
   corrupt; they say nothing about what was pointed at the camera.
2. Extract a frame from every candidate artifact and LOOK at it before it enters an edit.
   One ffmpeg -ss N -frames:v 1 per candidate. Cheap, and it is the only check that works.
3. Prefer the official/broadcaster channel upload over a same-titled re-upload with similar
   view counts. Re-uploads are where the derivative layer hides.
4. This generalises the existing archive-first rule: per-scene search finds the derivative
   layer, and so does per-scene DOWNLOAD if you never look at the pixels.

Same session also found the inverse for a good clip: the Bloomberg Juicero test video is
clean but heavily branded with burned-in captions, so it carries Content ID risk and is
journalism rather than a company artifact. Frame-checking surfaces that too - you see the
network bug and can plan around it.

Related: [[source-a-piece-from-one-archive-of-the-event-not-one-search-]],
[[yt-dlp-video-downloads-403-from-this-machine-s-vpn-egress-ip]]
