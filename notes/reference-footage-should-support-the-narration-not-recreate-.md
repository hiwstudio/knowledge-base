---
title: Reference footage should support the narration, not recreate it: a relevance ladder plus shortlist-and-choose turns sourcing from a bottleneck into one round
tags: b-roll, sourcing, video-pipeline, mixfix, research, prompting
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-05
updated: 2026-08-05
---

What: MixFix SPLIT sourcing went from 4/6 scenes covered after ~15 rounds of trial and error, to
6/6 at 100% coverage in 2 rounds — same source video, same engine. The fix was policy, not code
quality.

The root cause was a judging error, not a search error. The engine (and I) rejected clips for not
being the EXACT moment described: real fight footage scored 72% for being round 1 instead of the
finish; footage of the right person was rejected for being a different day. Meanwhile the actual
professional practice is the opposite.

Research (see mixfix-engine/SOURCING.md for links):
- Inside The Edit: editors match EMOTIONAL alignment at that instant; the named failure mode is
  "generic wallpaper" — genericness, NOT inexactness.
- B-Script (arXiv 1902.11216, automated B-roll): editors picked from the 3rd-4th search result on
  average and preferred browsing a shortlist to one automated pick. Expert agreement on placement
  was 15.2% — there is no single correct clip to hold out for.
- Ken Burns / IDA archival practice: gather 40-50x what you use; let the archive dictate the story
  rather than forcing a specific shot.

What was implemented:
1. RELEVANCE LADDER in the schema — exact | subject | topic all ACCEPT; only generic | wrong fail.
   'subject' = the named person/place/thing at a different moment, which is what editors cut with
   most of the time. The validator rejects choosing a clip the judge itself labelled generic/wrong.
2. SHORTLIST-AND-CHOOSE replaces one-candidate-per-run. Download N=3, attach every candidate's
   frames namespaced c0_/c1_/c2_, raise ONE `select_clip` task returning {choice|null, tier,
   confidence, reason}. Same downloads, a third of the rounds. This is the single biggest win.
3. PRESENTATION GATE independent of relevance — filmed-off-a-TV (bezel/moire), nested
   picture-in-picture (reaction/watchalong layouts), heavy watermarks, too soft at pane width.
   A resolution check CANNOT see these: it measures the file, not the picture inside it.
4. QUERY STYLE: name the FOOTAGE not the topic. Transcript ranking surfaces people TALKING about
   an event, because that is where the words are; the event footage is silent. Add "full fight",
   "highlights", "round 4", "slow motion replay".
5. LEARNING LOOP with zero new storage: accepted clips already store channel/title/tier in asset
   provenance, so proven_sources() reads them back and feeds the next plan stage as a hint.
6. prefer_shallow(): the rank already demoted deep offsets but a window 44 MINUTES into a video
   still placed second and burned 2x600s timeouts. Prefer shallow outright, never returning empty.

Gotcha worth keeping: a shortlist must start at candidate_idx, and record the ACCEPTED clip's
ABSOLUTE index — the review board rejects a clip by advancing that cursor, so a slot-relative
index makes a rejected clip get re-offered forever.

Use when: any pipeline that auto-sources B-roll/reference footage (MixFix MIX/FIX/SPLIT, CutLab,
Viral Clip Engine), or any AI judging task where "is this the right one" is being asked one
candidate at a time.

Evidence: mixfix-engine/SOURCING.md, tests/test_sourcing.py (14 tests), coverage 78.2% -> 100.0%
on projects/split-pilot.
