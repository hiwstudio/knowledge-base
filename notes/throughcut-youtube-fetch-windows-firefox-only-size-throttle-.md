---
title: ThroughCut YouTube fetch: Windows+Firefox only, size throttle, silence when hot, full-file hang fallback
tags: throughcut, mixfix, yt-dlp, throttling, firefox, cookies, networking, discipline
agent: unknown
confidence: medium
created: 2026-09-08
updated: 2026-09-08
---

Operator brief 2026-09-08 after jre-jacobsen-2534 extract failures.

WHERE: Never download source on the assistant cloud VM (datacenter IP, no browser sessions) — YouTube throttles to zero bytes. Every fetch on GREATNESS Windows through MixFix using Firefox cookies. Stale cookies.txt overrides cookies_from_browser firefox and can 403; prefer live Firefox cookies.

BEHAVIOR (not a bug): YouTube throttles range requests by SIZE not speed. 40-90s slices clean; 8-min windows get forced sleep and deliver nothing 20-30 min. Engine chunks ~90s and stitches — never one long single request. Throttle is intermittent minute-to-minute; same command fails then succeeds — retry the chunk, do not hunt engine bugs. Completed chunks stay on disk. Diff actual argv before blaming code.

STALL GUARD: watches file growth; forced sleep looks stuck. Before changing settings, time a bare 40s hand slice with Firefox cookies. Clean = guard too tight. Also-slow = real throttle.

WHEN THROTTLED: stop completely 30-60 min true silence, then one light probe. Tight retry loops make it worse (can drive 37 KiB/s to nearly nothing for the session).

HANG FALLBACK: kill section fetch, full-download source on Windows, ffmpeg-cut window with ~1.5s pad into the path the engine expects, continue. Short sections: full-file often cheaper than waiting. Exhausted sourced cutaways do not auto-retry — cut locally and tell user for hand splice.
