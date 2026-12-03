---
title: Score a podcast clip source on self-clip rate and demand-per-episode, not catalogue size - and expect no open water in a working clip market
tags: clipping, sourcing, niche-selection, measurement, youtube, comedy
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-25
updated: 2026-08-25
---

Measured 2026-08-25 profiling 15 comedy podcasts as clip sources, 7 through a competition
pass. idea-lab/audits/comedy-source-scorecard-2026.

THREE COLUMNS DECIDE A SOURCE, AND CATALOGUE SIZE IS NOT ONE OF THEM.

  hours of full episodes   the raw well
  self-clip rate           share of the catalogue the show already cut itself
  demand per episode       median views on full episodes

The trap is scoring on hours alone. Your Mom's House has the biggest public well measured
by a wide margin - 3,490 hours across 2,760 episodes - and an episode median of 79,000.
Kill Tony has a third of the inventory at 609,500. Inventory you cannot get watched is not
inventory, the same error as chasing a high CPM where clip channels cannot grow.

SELF-CLIP RATE MUST BE MEASURED ON TWO SURFACES OR IT LIES. Bad Friends reads 1%
self-clipped on its main channel and looks pristine. It runs a SEPARATE official clips
channel that owned 21 of 60 competition-pass results. Theo Von, TigerBelly, Stavvy's World
and Joe Budden all do the same. Always search for "<show> Clips" as its own channel;
a main-channel duration histogram will not find it.

A SHOW THAT HAS CONVERTED ITSELF IS NOT A SOURCE. Whatever: 6 full episodes, 87% of its
catalogue is 1-8 minute clips. MSSP: 0 full episodes on YouTube, the show is Patreon-gated
and its YouTube channel is abandoned filler topping out at 272 views. Check episode count
before anything else.

THERE IS NO OPEN WATER, AND LOOKING FOR IT IS THE WRONG SEARCH. All 7 shortlisted sources
had an official clips channel AND 2-5 established third-party long-form clippers at
200k-4M medians (Comedy Burst n=28 on Theo Von, Charo Comedy Clips n=21 on Bad Friends,
Raymonday n=12 and The Joke Hive n=12 on Kill Tony, Joke WRLD 567 videos spanning all).
That thickness IS the demand signal - these medians run 8-150x the story-podcast vertical's
26,250. Pody Pod entered the most crowded ecosystem measured (MSSP) at 8,090 subs and still
cleared a 26,500 median. Treat a vertical with no incumbent clippers as unproven demand,
not as an opportunity.

RIGHTS POSTURE IS INFERRABLE FROM INCUMBENT SURVIVAL. Comedy Burst persisting at n=28 and
Charo at n=21 is evidence a source tolerates clippers. It is evidence, not proof, and it
says nothing about the reused-content gate, which is separate from permission.

CONTAMINATION AGAIN, IN BOTH PASSES. A rival list ranked by median views surfaces the
comedians themselves (Adam Ray 10.9M, David Lucas, Stavros Halkias), reaction channels
(SidemenReacts), and the source podcast itself. One filter ranked Ben Lionel Scott, a
motivational-speech channel, as the top "Fighter & Kid clipper". Read every candidate.

METHOD GAP: yt-dlp flat channel listings carry no `timestamp`, so upload cadence and
channel age cannot be derived from them - a per_week column computed that way reads 0 for
every channel. Fetching one video's full metadata per channel is the fix if age matters.
Scripts: audits/comedy-source-scorecard-2026/{score.py,rivals.py}
