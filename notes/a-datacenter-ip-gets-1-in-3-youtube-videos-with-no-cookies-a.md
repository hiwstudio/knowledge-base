---
title: A datacenter IP gets ~1 in 3 YouTube videos with no cookies, at full quality - the block is per-video, not per-request
tags: yt-dlp, youtube, networking, clipable, measurement, architecture
project: clipable
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25, GitHub Actions ubuntu-latest (Azure IP), no cookies, three URLs,
repeated across three runs.

    home residential IP : 3/3 direct, no cookies, 169MB
    datacenter IP       : 1/3, "Sign in to confirm you're not a bot" on the other two

The pattern held across every run: the SAME two URLs failed and the SAME one succeeded.
So it is not a random rate limit or a per-request coin flip - it is per-video gating.
Do not model this as "N% of requests succeed"; model it as "some sources are reachable
from a datacenter and some are not", which is a much worse property for a product,
because a user pastes a specific URL and expects that one to work.

The one success was NOT degraded: 33.8MB, 1080p, 213s - byte-identical in size to the
home pull. An earlier run that showed 3.4MB for the same video was a partial capture,
not a low-quality format. Do not conclude "datacenter gets you 360p"; when it works it
works fully.

Architectural consequence for ClipAble: the worker runs where the residential IP is.
The job table is polled, so the worker needs no inbound port and no public address -
the web tier can sit on any free host while acquisition happens at home. Residential
proxies are what competitors pay for; a home connection is the same asset for free.

Method warning, learned the hard way in the same session: probe()/telemetry threw
FileNotFoundError when ffprobe was missing on the runner, which turned a working
download into a reported FAILURE and printed 0% when the truth was 33%. Telemetry in a
measurement harness must degrade to zeros, never raise. A harness that lies is worse
than no harness.
