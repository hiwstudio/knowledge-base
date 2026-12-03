---
title: Absence of search results is not an underserved market - count incumbents AND their views-per-sub, against a control vertical
tags: research, method, niche-selection, measurement, youtube-api, clipping
project: scientist
agent: claude-code
confidence: high
created: 2026-08-09
updated: 2026-08-09
---

﻿Ran a clipper-supply audit (Experiment #4 of Scientist clipping-network-2026) that overturned my own recommendation from the same project, and the reason generalises.

The desk research said women's sports was the best underdeveloped clipping ecosystem. Evidence was high-trust: Nielsen 46 billion minutes consumed 2025, WNBA viewership +12% YoY, 18-34 female audience doubled, $200M/yr rights deal starting 2026, McKinsey naming a $2.5B monetization gap. None of that is wrong.

The audit (1,132 YouTube channels, 7 verticals, 3 men's controls, identical method) showed the opposite:
  womens-basketball  43 clip channels, median 971 views/clip   <- lowest of all 7 verticals
  CONTROL-mens-mma   46 clip channels, median 7,013 views/clip
  Official WNBA-on-NBC channel: median 393 views per clip.
  Zero of 43 women's-basketball channels under 50k subs exceed 25k median views. Men's MMA and NBA each have one.
Measured mid-season, at peak attention, with everyone already posting at max cadence.

The error: I inferred short-form clip demand from broadcast/streaming viewership growth. Those are two different demand curves. Audience growth on TV does not imply appetite for third-party clips of it. I had even flagged the inference as resting on absence of evidence - and still recommended it.

Generalisable rules:

1. "No search results, therefore underserved" is not evidence of an opening. It is evidence about search. Absence of supply and absence of demand look identical from the outside, and the second is far more common.

2. Count the incumbents AND their performance. Channel count alone is uninterpretable. The diagnostic that actually separates "opening" from "mirage" is: are there small accounts massively outperforming their subscriber count? One channel at 23k subs doing 111k median views says demand exceeds supply. Forty-three channels at max cadence doing triple-digit views says the opposite, loudly.

3. Always measure a control vertical with the identical method. A number with no baseline cannot be read. Half my verticals turned out contaminated by search relevance (a query for "womens sports interview clips" returned ESPN, GQ, Jubilee and a magician) - the controls are what made that visible.

4. Prefer measuring the thing over measuring a proxy for it. One afternoon of API calls beat five passes of desk research on high-quality sources, because the sources were about an adjacent market.

Reusable script: C:\Users\ALLTRON\scientist\projects\clipping-network-2026\audit\supply_audit.py - takes a dict of verticals to search queries, profiles cadence/duration/views per channel, caches per vertical, resumes after quota or network failure.
