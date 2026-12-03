---
title: Going Concern production runs on MixFix MIX - a bespoke ffmpeg assembly re-derived what the engine already had in config and produced 2x-too-long scenes
tags: mixfix, going-concern, production, engines, workflow, reuse, pacing
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-26
updated: 2026-08-26
---

2026-08-26. I built a custom ffmpeg picture-cut pipeline for the Going Concern channel
instead of using MixFix MIX. The user rejected the result. The review is in
idea-lab/going-concern/PRODUCTION-SYSTEM.md. Recording the lesson because the failure mode
is general.

MixFix MIX's README describes the exact format we were making:
  topic -> script -> voiceover -> Timing Map -> scenes -> visual plan -> auto-sourced,
  ranked, vision-verified clips -> reviewable timeline -> render -> QA -> export.

Things I "discovered" the hard way that the engine already had:
  - PATH ffmpeg is ImageMagick 4.2.3      -> config.yaml `ffmpeg_dir` pins Gyan
  - loudnorm one-pass undershoots         -> lessons/render-qa-thresholds.md, tol 3.0
  - blackdetect false-fails dark cards    -> same lesson (uncovered cards are 0x303030)
  - freezedetect false-fails slow stills  -> max_freeze_s 12, "static is a feature"
  - YouTube section throttling            -> research.min_interval_s 12.0

MEASURED comparison, voyager-1 (accepted, MixFix MIX) vs my assembly (rejected):
  runtime        6:42            vs 11:34
  scenes         46              vs 29
  median scene   8.2s            vs 17.1s     <- 2.1x too long
  max scene      15.5s           vs 75.0s
  scenes >30s    0               vs 11
  visuals        23 sourced + 23 GENERATED  vs 3 archive clips reused + 6 text cards
  transitions    0.4s crossfade  vs hard cuts

What actually makes the MIX output work:
  1. Judgement enters at topic.json (topic + explicit ANGLE + long pre-written research +
     target_length_s), not during the edit.
  2. One idea per scene at ~8s.
  3. Half the visuals GENERATED, not sourced - stop stretching generic footage.
  4. A project-wide `style_lock`: byte-identical prompt block on every generated image, so
     an episode looks like one piece and the series like one channel.
  5. The timeline approval gate is the USER's; the operator never approves it.
  6. HANDPICKS.md records hand-picked windows AND why the ranker missed them.

Generalisable: research should choose topics, hooks and packaging. The moment research
starts dictating FORMAT (my "narrator only supplies numbers, footage makes every claim"
rule, derived from a Shorts finding), it produces 75-second holds on a static image.
Prior verified research is not wasted - it is the `research` field of topic.json.

Related: [[give-each-format-its-own-engine-folder-registering-into-a-sh]],
[[script-length-must-be-measured-with-a-word-count-script-neve]]
