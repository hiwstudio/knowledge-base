---
title: Time a metadata call on an unrelated video before theorising about a stalled yt-dlp fetch
tags: yt-dlp, debugging, method, networking, throttling, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-27
updated: 2026-08-27
---

Found 2026-08-26 building MixFix ASSEMBLY mode. Every run failed:
`FAILED at assembly_extract: network call timed out after 1895s`.

Four hypotheses investigated, ALL FOUR WRONG. Real cause: global YouTube
throttling of the machine, substantially self-inflicted by the volume of yt-dlp
calls made while debugging.

THE MEASUREMENT THAT ENDED IT (should have been the first command run):

  yt-dlp --simulate --print "%(duration)s" <target video>      98.3s
  yt-dlp --simulate --print "%(duration)s" <UNRELATED video>  124.3s

Normally seconds. The unrelated video was SLOWER, so nothing about the target,
the window, the format or the code was involved. The logs said it outright once
actually read: every stalled attempt sat in `Downloading webpage`, retrying. The
media transfer was never reached, which is why no .part file ever appeared.

THE FOUR WRONG TURNS, each of which fit the evidence in hand:

1. "AV1 ignores the --download-sections seek" (a REAL documented failure in this
   same repo). Disproved: `--simulate --print %(format_id)s` returned 135+140 /
   avc1 for both the permissive selector and an avc1-only one.
2. "Long windows stall, short ones don't." Every success had been a 77s window,
   every failure a 631s one. Running the missing cell inverted it within the
   minute: long pulled 4.46MB, short pulled 0.
3. "It's the player client" - every stalled ffmpeg carried c=VISIONOS. Forcing
   web_safari and tv changed nothing; all three got 0.00 MB in 75s because none
   reached media.
4. "A hung media read." Led to adding `-rw_timeout` to the ffmpeg downloader
   args. Worth keeping as a guard, but irrelevant to this failure.

DO THIS FIRST, always, when any yt-dlp/network stage stalls:
`yt-dlp --simulate --print "%(duration)s" <SOME UNRELATED VIDEO>`
One command. If it is slow, the link or the rate limit is the problem and every
theory about codecs, windows, clients and offsets is noise.

AND: debugging a rate limit by retrying it MAKES IT WORSE. Throttling deepened
across the session because of the measure-and-retry loop used to investigate it.
Early attempts genuinely succeeded, which is exactly what made the failure look
transient and random and sent the investigation hunting for a mechanism. Back off
and re-measure later instead of tightening the loop.

Applies to every yt-dlp-based engine here: mixfix, clipinn, viral-clip-engine,
recap-lab. Related: [[yt-dlp-video-downloads-403-from-this-machine-s-vpn-egress-ip]],
[[a-datacenter-ip-gets-1-in-3-youtube-videos-with-no-cookies-a]],
[[deep-seek-section-timeouts-are-a-network-health-signal-not-a]] - that last one
reached the same conclusion on a different stage and was not consulted in time.
