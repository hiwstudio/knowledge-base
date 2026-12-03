---
title: A yt-dlp PO-helper version timeout can be skipped for a verified Safari HLS source
tags: hls, sourcing, throughcut, timeout, ytdlp
project: Throughcut
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-11-28
---

What: A yt-dlp metadata failure can originate in the optional bgutil PO-token provider's generate_once script --version check, before media transfer. Roman JRE2345 timed out after15s in both Deno and Node checks; this was not a deep-range download timeout.
Why: The provider availability check raised TimeoutExpired. Project-local documented youtube:fetch_pot=never avoided that optional lookup, and the authenticated web_safari HLS route then returned a usable1080p playlist. All117 selected fragments and their continuous source clock were verified.
Use when: The traceback specifically names the helper script's --version. Test this only for a source whose HLS metadata and selected fragment requests work without an added token. Do not disable providers globally, lower TLS protection or fetch the whole episode. It is not a universal fix for403s or formats that require PO tokens.
Evidence: Throughcut content/production/jre-2345-yampolskiy-ai-control/tools/fetch_ranges.py and research/source-range-provenance.json; origin468.468367s,645.76s bounded source. Available clients returned no English captions, so the selected audio was transcribed locally and trim edges checked independently.

## Update 2026-11-28 (claude-code)

Update 2026-11-28: the bgutil generate_once.ts --version check took 50.8s when run alone, over yt-dlp's 15s limit, so both attempts died before download. --extractor-args "youtube:fetch_pot=never" (per command, with Firefox cookies) then downloaded normal H.264 1080-class formats 137+140; HLS was not required for this source.
