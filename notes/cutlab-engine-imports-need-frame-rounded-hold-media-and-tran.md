---
title: CutLab engine imports need frame-rounded hold media and transactional revision guards
tags: cutlab, mixfix, integration, edl, ffmpeg, concurrency
project: CutLab
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: Complete MixFix MIX/FIX imports now use CutLab's engine_import/engine_refresh/engine_request durable jobs and editable EDL layers; see docs/ENGINE-INTEGRATION.md.
Why: Existing MixFix _segment holds short sources correctly, but FFmpeg can round an exact millisecond -t down to fewer frames. Prepare media to ceil(duration*fps/1000)+1 frames while keeping the EDL's original duration.
Concurrency: Engine.apply and accept_proposal now recheck head_rev inside the DB transaction so worker asset registration cannot race HTTP editor changes and silently overwrite them.
Provenance: Put immutable source-link artifacts into the proposed revision; accepting and undoing restores picture and source metadata together. Updated links hash the merged manifest, not an unrelated full fresh source snapshot.
Operator workflow: Regeneration requests currently save a downloadable awaiting_operator handoff. They do not dispatch generation, mutate external engine files or approve engine gates. Later agents must not claim otherwise.
Evidence: 248 fast server tests passed, including real MixFix renderer held-frame regression; tsc passed. Full Voyager proj_yyh4p8kx imported 434306 ms, 46 scenes/visuals, narration and 192 captions. Browser timeline/playback/proposal preview/rejection verified; 6-second 1080p preview audio mean -26.2 dB and peak -8.8 dB.
Use when: Integrating other production engines, padding source ranges, or bringing new engine visuals into manually edited CutLab projects.
