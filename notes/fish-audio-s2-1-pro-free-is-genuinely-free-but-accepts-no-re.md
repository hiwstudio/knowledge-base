---
title: Fish Audio s2.1-pro-free is genuinely free but accepts no reference_id - custom voices are a paid-tier feature
tags: api, cost, fish-audio, going-concern, recap-engine, tts, voiceover
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-09-02
---

Measured 2026-08-25 while generating the Going Concern Juicero voiceover.

Model tiers on this account, same key, same short test sentence:

  s2.1-pro-free   + reference_id  -> HTTP 400 {"message":"Reference not found"}
  s2.1-pro-free   + NO reference  -> 200 OK, audio returned, no credit consumed
  s2.1-pro        (paid)          -> HTTP 402 Insufficient API credit
  s1-mini         (paid)          -> HTTP 402
  speech-1.6      (paid)          -> HTTP 402

The 400 is NOT a bad voice id. Tested five different public voices with high task counts
(Investigative Documentary Narrator, Documentary Narrator, british male calm, Narrator,
Sarah) - every one returned "Reference not found" on the free model and none of them are
private. Custom/reference voices are simply a paid-tier capability. On free you get the
default voice or nothing.

Consequences:
- A free-tier run cannot honour a brand profile's voice choice. Flag the output as
  provisional (I set scratch:true in the timing manifest whenever model endswith "-free").
- Do not build a voice-selection step for a free-tier pipeline; it cannot be satisfied.
- longform-pilots/config/fish.json already had defaultModel "s2.1-pro-free". I hardcoded
  "s2.1-pro" in a new tool and hit 402. READ THE EXISTING CONFIG before choosing a model.

Also: a long sequential run (77 calls) reliably hits
ConnectionResetError 10054 / "Connection aborted". Wrap the call in retry-with-backoff, but
retry ONLY transport errors and 5xx/429 - retrying a 402 or 400 burns time on a real answer.
Combine with --skip-existing so a crashed run resumes instead of re-spending.

Measured rates for runtime planning, same 1,274-word script:
  piper en_US-lessac-medium  ~190 wpm  -> 10.48 min total
  fish s2.1-pro-free         ~164 wpm  -> 11.56 min total
  profile target             145 wpm   -> ~12.6 min expected
Every engine speaks faster than the profile assumes, so cue times in a timing map shift
with the engine. Treat absolute times as provisional until the final voice is locked.

Related: [[always-dry-run-a-script-to-tts-parser-and-read-the-extracted]]

## Update 2026-09-02 (claude-code)

## Update 2026-09-02 (recap-engine) - the reference_id limit is GONE

Re-measured on the same account/key while wiring Fish Audio into the recap engine:

  s2.1-pro-free  + NO reference                          -> 200 OK
  s2.1-pro-free  + reference_id d67524ad... (Andrew US)  -> 200 OK, 217 KB audio
  s1 / speech-1.6 (paid)                                 -> still 402 Insufficient API credit

So the title's claim no longer holds: a PUBLIC voice reference DOES work on the
free model now. The 2026-08-25 400 "Reference not found" was a temporary
platform state, not a permanent tier boundary. Consequence: a free-tier run CAN
honour a brand voice - re-test rather than assuming the free tier is
default-voice-only. What is still true: every paid model 402s on this account.

Voice search is free too: GET https://api.fish.audio/model?title=<q>&sort_by=task_count
with the same bearer key returns _id/title/task_count, so candidate narrator
voices can be shortlisted and sampled without the website.

Measured reading rate for script budgeting: s2.1-pro-free default voice runs
~199 wpm on recap-style prose (Piper lessac ~200), so one NARRATION_WPM=200
covers both engines.
