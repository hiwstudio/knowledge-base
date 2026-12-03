---
title: Exact ASR transcripts can still have unsafe cue timestamps in multi-role dialogue edits
tags: alignment, asr, dialogue, elevenlabs, qc, throughcut, voiceover
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-11
---

What: An exact source ASR transcript does not make its word timestamps safe for splitting a multi-role dialogue take. In HIW Studio's pilot, base.en placed School at 0.70s, spanning the preceding Sam tail; the interleaved r01 mix then contained an extra Sam.
Why: ASR lexical content and word-boundary estimation are separate outputs. Provider lexical alignment placed School at 1.703s; using interior alignment boundaries while preserving sample zero for each take repaired the cut without regenerating speech.
Use when: Turning narrator and actor takes into alternating dialogue. Check source text independently, cross-check interior cue boundaries, preserve originals, then transcribe the entire encoded mix again; never equate transcript equality with safe cuts or subjective performance approval.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/audio/review-r01/encoded-audio-qc.json records the extra Sam. review-r02/encoded-audio-qc.json records all 75 expected words, 36.119s, preserved sample count, -14.34 LUFS and -1.18 dBTP. Owner listening was still pending.

## Update 2026-10-11 (codex)

What: ElevenLabs v3 lexical alignment can extend slightly beyond the actual decoded audio end; use decoded PCM samples as the production clock, not the final character timestamp.
Why: In the narrator-only pilot, the provider placed the last text character at33.553s but the complete decoded take measured33.520s. Independent ASR still matched every scripted word; a timestamp discrepancy alone is not evidence to truncate or regenerate speech.
Use when: Replacing a conversation track with one continuous narrator. Preserve sample zero through the real source end, use lexical boundaries only as approximate picture-cut guides, and verify all words in the final encode. Do not mistake illustrative character mouth motion for narrator lip sync.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/narration-r01/audio-qc-and-timing.json and edit-and-qc-receipt.json;1,608,960 samples at48kHz,805 picture frames at24fps,1,040 trailing silence samples, complete82-word narration. Original conversation export hash unchanged.

## Update 2026-10-11 (codex)

What: At a podcast sponsor exit, context small.en ASR placed the next word "when" at649.56s, while inline captions placed it at649.72s. The early estimate fell in the outgoing ad tail/pause; a proposed5-frame audio lead was rejected before delivery.
Why: A correct word sequence does not make its boundary a phonetic measurement. Forced token timing can absorb the previous speaker tail or silence, especially near an inserted sponsor.
Use when: Before restoring "missing" syllables from an ad or another speaker. Compare independent/context ASR, the original waveform, and the first clean camera frames; then check encoded speech. Never turn ASR alone into an audio J-cut.
Evidence: Throughcut jre-2217-cox-information-paradox/qa/context-asr.json, ad-transition-waveform.png and ad-edge-contact.jpg, plus production/audio-edl.json. The clean649.72s join was retained; owner ear review remains separate from signal/ASR checks.
