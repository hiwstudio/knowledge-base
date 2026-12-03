---
title: Ration SOURCED cutaways to a few long clips and generate the rest - sourcing is the only part of MixFix assembly that stalls
tags: mixfix, assembly, sourcing, cutaways, throttling, strategy, workflow
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-31
updated: 2026-08-31
---

Operator decision 2026-08-31 after sourcing repeatedly blocked production.

THE PROBLEM: every SOURCED (visual_type "video") cutaway costs a YouTube search plus a
range-fetch. Range-fetches are the only part of the assembly pipeline that stalls under
throttling, so a plan with 12-20 sourced cutaways cannot finish on a rate-limited link —
and that one stage burned more wall-clock than everything else combined across several
sessions. Generated visuals cost NO YouTube bandwidth and never stall.

THE POLICY (now enforced in the schema, not just the prompt):
  assembly.max_sourced      4      hard cap on visual_type "video" per plan
  assembly.sourced_min_s   10.0    sourced clips are FEW but LONG...
  assembly.sourced_max_s   20.0    ...10-20s each, not 4-second flashes
Cutaway COUNT stays 12-20 (inserts_per_min); only the sourced share is capped. Everything
else is "generate" (a timed sequence of generated shots) or "image" (one still).

Two schema rules carry it:
- validate_insert_plan counts visual_type=="video" and rejects a plan over max_sourced,
  with a message telling the planner to spend those slots where real footage is
  irreplaceable and generate the rest.
- The per-cutaway length ceiling is now TYPE-DEPENDENT: sourced clips get
  context["sourced_max_ms"] (20s) because real footage needs room to read; image/generate
  keep fix.max_cover_s (8s) because a still held 20s is dead air.
Tests: test_sourced_cutaways_are_capped_by_the_budget,
test_a_sourced_cutaway_may_run_longer_than_a_generated_one.

WHY FEWER-BUT-LONGER IS ALSO BETTER EDITING: one 15s clip is one fetch; three 5s flashes
are three fetches AND read as churn. The cost saving and the craft point agree.

IMAGE GENERATION uses the Grok/xAI account via gemini_image.py (grok first, see that
note). Operator instruction: prefer generated IMAGES and motion/montage over generated
VIDEO — video generation is expensive; if any is used at all it should be one or two
shots, and through Grok CLI/account, never a paid OpenRouter video API.
