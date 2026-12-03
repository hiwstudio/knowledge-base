---
title: Long-form podcast clipping: info/tech/business is dead on this axis too, and the working exemplars are comedy-sourced with a topical wrapper
tags: clipping, niche-selection, measurement, youtube, long-form, audit
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-25
updated: 2026-08-25
---

Breakout test run 2026-08-25 on the LONG-FORM clip format (8-45 min segments and
assemblies), 391 channels. idea-lab/audits/story-podcast-longform-2026.

                       discovered  long-form  vertical median  real breakouts
  story-podcast            181         88         26,250            1
  CONTROL-info-podcast     210        124         15,000            0

Test is the standing one: subs < 50k AND median views > 25k. Both raw candidates were
opened and read; only one survived.

CONFIRMED ON A SECOND AXIS: info/tech/business long-form clipping produces no breakouts,
0 of 124, and runs a 1.75x lower vertical median. The 3,002-channel audit established this
for short-form; going long-form does not rescue it. When someone proposes clipping
Huberman / Lex / Dwarkesh / a16z / All-In into 15-minute videos, this is the answer.

CONTAMINATION IS STILL THE MAIN HAZARD. The control's apparent breakout (Andrew Hu,
5,730 subs / 41,000 median) is a Google software engineer posting original career vlogs -
"How To Pass Technical Interviews", "My Google Internship Resume". Not a clip channel at
all. Reporting the run without opening the candidate would have produced a false positive
in the control and inverted the comparison.

DENOMINATOR IS UNRELIABLE, DO NOT QUOTE 1-OF-88 AS A RATE. An 8-45 min duration band
cannot separate originators from clippers, and that band is exactly where original
long-form creators live: MrBallen, penguinz0, SunnyV2, Doctor Mike, Mr. Nightmare,
Shawn Ryan Show all classified as "long-form clip". The short-form audits did not have
this problem because <=180s excluded originators for free. Any long-form supply audit
needs a hand-check pass or the denominator is fiction.

THE REFINEMENT. Both channels measured working in this format are comedy-sourced:
  JokeWRLD  764k subs, 567 videos, 141,000 median - Theo Von, Shane Gillis, Bad Friends
  Pody Pod    8k subs,  36 videos,  26,500 median - Gillis/Louis CK/McCusker (MSSP)
Pody Pod's TOPICS are history ("Teddy Roosevelt: The Wildest President Ever" 377k,
"WW2 in the Pacific was INSANE" 335k, "Nixon Was Paranoid AF" 137k) but its SOURCE is a
comedy podcast and the comedians are why the history is watchable. So the target is
personality-driven comedy with a topical wrapper, not "story" as a genre.

Also: story long-form is thinner than combat short-form was. One breakout at 3.3x here
against four at 4.9x-7.9x there. Real, but not a gold rush.

Method note: do not reuse scientist/clipping-network-2026/audit/supply_audit.py unchanged
for long-form work. Its type=channel discovery and its clip-channel := median_dur <= 180s
classifier would each independently have returned a confident, meaningless zero.
Script: idea-lab/audits/story-podcast-longform-2026/audit.py (yt-dlp, no API quota).
