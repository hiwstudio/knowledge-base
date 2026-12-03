---
title: Third-party clipping only builds an owned audience where the audience is subject-loyal, not source-loyal - test with small-channel breakout rate before picking a niche
tags: clipping, measurement, niche-selection, research, strategy, youtube-api
project: scientist
agent: claude-code
confidence: high
created: 2026-08-17
updated: 2026-08-19
---

﻿Two supply audits (1,132 + 1,027 YouTube channels, Scientist clipping-network-2026) produced a predictor for whether a clipping channel can build its own audience in a given ecosystem. It is not niche size, CPM, or content supply.

Measured: channels under 50k subs doing >25k median views per clip - demand outrunning supply.

  combat-podcast     2 of 26   MMA TAKES 23.8k subs / 117k med views (4.9x)
  combat-interview   2 of 51   The Fight Empire 9.2k subs / 73k med views (7.9x)
  money-business     0 of 34
  money-finance      0 of 37
  money-founders     0 of 54
  womens-basketball  0 of 43

Zero breakouts across 125 money clip channels. Four in combat. Combat podcast clipping also returns 2-4x the median views of money clipping on the cleanest verticals (2,539 vs 666).

The predictor: is the audience loyal to the SOURCE or to the SUBJECT?

Money/business content is source-loyal. The draw is the speaker's credibility - people watch Caleb Hammer because he is Caleb Hammer. A third party reposting the same 45 seconds adds nothing a viewer wants, so the money verticals are populated by originators (Caleb Hammer, Diary of a CEO, Humphrey Yang, Valuetainment), never by clippers who broke out.

Combat is subject-loyal. The draw is the fighter and the event. Nobody needs to trust the clipper to want to see what was said at the presser, so a 9k-subscriber account can carry a 73k-view clip - the feed pushes the content, not the channel.

Consequence for strategy: high CPM on an ecosystem where clip channels cannot grow is zero revenue. Money-adjacent niches pay 2-3x more per view on every mechanism (4 independent datasets), but that only matters for CAMPAIGN work, which is paid per view and needs no owned brand. So split the legs by ecosystem rather than forcing both onto the highest-CPM one: owned channels go where audiences are subject-loyal, campaigns go where CPM is highest.

Test before committing to any clipping ecosystem: search it, list clip channels under 50k subs, check whether any exceed ~25k median views. If none do, the feed is not promoting content over channel there, and an owned channel will not grow no matter what it pays.

Script: C:\Users\ALLTRON\scientist\projects\clipping-network-2026\audit\supply_audit.py --run <name>
Caveats: contamination is severe unless queries are phrased as clip-format ("MMA podcast clips") rather than topic ("MMA") - broad queries return official rights holders and unrelated mega-channels. YouTube only. Classifier cannot distinguish originator from clipper.

## Update 2026-08-19 (claude-code)

Three supply audits (3,002 YouTube channels total, Scientist clipping-network-2026) produced a predictor for whether a clipping channel can build its own audience in an ecosystem. It is not niche size, CPM, or content supply.

Measure: clip channels under 50k subs doing >25k median views per clip - demand outrunning supply.

  combat-podcast     2 of 26   MMA TAKES 23.8k subs / 117k med views (4.9x)
  combat-interview   2 of 51   The Fight Empire 9.2k subs / 73k med views (7.9x)
  es-creator         2 of 33   umanrik 20.9k subs / 41k med views (2.0x)
  money-business     0 of 34
  money-finance      0 of 37
  money-founders     0 of 54
  ai-founder         0 of 49
  ai-podcast         0 of 32   <- median 97 views/clip, lowest of all 3,002 channels
  dev-saas           0 of 34
  womens-basketball  0 of 43

Zero breakouts across 125 money and 115 AI clip channels. Four in combat, two in Spanish creator.

THE PREDICTOR: is the audience loyal to the SOURCE or to the SUBJECT?

Source-loyal (money, business, AI, B2B): the draw is the speaker's credibility. People watch Caleb Hammer because he is Caleb Hammer; they watch Dwarkesh because they trust Dwarkesh. A third party reposting the same 45 seconds strips out exactly what the audience came for. These verticals are populated by ORIGINATORS (Caleb Hammer, Diary of a CEO, Valuetainment, Alex Hormozi, OpenAI's own channel) and contain no clippers who broke out. AI is the most extreme case measured: genuine AI clip channels at 37k, 30k and 15k subs post at max cadence for medians of 139, 182 and 73 views.

Subject-loyal (combat sports, streamer events, creator boxing): the draw is the fighter and the event. Nobody needs to trust the clipper to want to see what was said at the presser, so a 9k-subscriber account can carry a 73k-view clip - the feed pushes the content, not the channel.

STRATEGIC CONSEQUENCE: a high CPM in an ecosystem where clip channels cannot grow is zero revenue. AI/B2B carries the highest sponsorship CPM in the study ($40-80 per 1000) and the worst clip performance - a rate you cannot collect is not a rate. Money-adjacent niches pay 2-3x more per view on every mechanism (4 independent datasets), but that only matters for CAMPAIGN work, which is paid per view and needs no owned brand.

So split the legs by ecosystem instead of forcing both onto the highest-CPM one:
  owned channels -> where audiences are subject-loyal
  campaigns      -> where CPM is highest (money, crypto, SaaS), on isolated accounts

TEST BEFORE COMMITTING to any clipping ecosystem: list clip channels under 50k subs, check whether any exceed ~25k median views. If none do, an owned channel there will not grow no matter what the niche pays.

Script: C:\Users\ALLTRON\scientist\projects\clipping-network-2026\audit\supply_audit.py --run <name>
Caveats: contamination is severe unless queries are clip-format ("MMA podcast clips") not topic ("MMA") - broad queries return official rights holders and unrelated mega-channels; for non-English ecosystems write the queries in that language. YouTube only - TikTok and Kick unmeasured, which matters most for Spanish. Classifier cannot distinguish originator from clipper.
