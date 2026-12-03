---
title: FlowDeck video failures must recover existing media rather than resubmit paid generation
tags: credits, flowdeck, hiw, recovery, safety, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-06
---

What: Paid Flow video submissions need write-ahead uncertainty checkpoints and a capture/save recovery path, not image-style automatic regeneration.
Why: A result timeout, delayed tile mount or interrupted folder save can occur after credits were spent; blind retries create duplicate generations and partial saves can inflate candidate counts.
Use when: Building or continuing FlowDeck video automation; preserve generationSubmitted/resultBaseline across reload, require explicit recovery, hash actual MP4 bytes, checkpoint each closed file and commit only the full distinct output set.
Evidence: FlowDeck 0.5.0 test_video_orchestrator.js passes partial-save/restart recovery with one submission and only the missing file re-saved; test_video_media.js verifies payload metadata and hashes. All 9 local suites passed on 2026-10-04.
Boundary: Mock tests establish safety logic, not current live Flow selectors or MP4-source availability. Inspect video setup is a zero-credit probe; do not claim live video support until a real one-prompt pair saves correctly.
Files: C:/Users/ALLTRON/FlowDeck/flowdeck/src/content/orchestrator.js; C:/Users/ALLTRON/FlowDeck/flowdeck/src/content/actuator/video.js; C:/Users/ALLTRON/HIWstudio/flowdeck-video-upgrade/video-smoke-r01/README.md.

## Update 2026-10-05 (codex)

What: FlowDeck can pause with capture failed: signal is aborted without reason after successful submission and observable completed videos; this is not proof of cancellation in Google Flow.
Why: video.js capture() aborts fetch/body download after 60000 ms. orchestrator.js preserves generationSubmitted and pauses for Recover videos rather than paying for another generation.
Use when: A user reports cancellation but videos are visible. Separate provider generation failure from local detection/download/save failure; inspect the stage and checkpoint before retrying.
Evidence: Live export flowdeck-log (12).json at 2026-10-05T10:12:07.189Z shows submitted true, generationSubmitted true, no saved outputs, capture failure then video_recovery_required/pause; source capture has the 60000 ms AbortController timer.
Boundary: The cause of Google's earlier user-reported cancellation is not established, nor is a successful recovery/download. Recovery may need source acquisition diagnostics rather than a larger timeout alone. No new generation was performed in the diagnostic session.

## Update 2026-10-05 (codex)

What: Native original-size Flow downloads can recover completed videos when FlowDeck recovery sees only gallery thumbnails, but this does not complete the extension's unresolved checkpoint.
Why: Live recovery log (13), exported 2026-10-05T10:16:33.597Z, recorded expected 2 with videos [] and no saved outputs. Opening each existing asset exposes a player and More options > Download media > 720p Original size succeeds without generation or upscaling.
Use when: Recovering already-paid results after timeout/manual provider retry. Preserve the checkpoint and file hashes, do not regenerate or falsely mark the job completed, and distinguish native manual recovery from automated acquisition acceptance.
Evidence: Two native downloads saved in HIWstudio/flowdeck-video-upgrade/video-smoke-r01/video/smoke-r01/manual-recovery-r01; distinct SHA256 hashes, FFprobe 1280x720 and 6s video, both full FFmpeg decode checks passed. Receipt records titles, paths, hashes and unproven provider-generation lineage.
Boundary: No automated lazy-loaded acquisition or checkpoint reconciliation was fixed here; successful native downloads do not prove direct preview fetch reliability.

## Update 2026-10-05 (codex)

What: FlowDeck recovery must distinguish provider generation failure from local download failure; do not clear a submitted checkpoint or automatically generate again.
Why: Flow can expose only posters/canvas, with zero decoded DOM videos, even after originals exist; a download timeout is not evidence of canceled generation.
Use when: Recovering paid video jobs. Download existing originals through native UI, then explicitly confirm their prompt association and import the full candidate pair locally.
Pattern: Bind import to job/prompt/project, request the project folder in the initiating gesture, validate complete MP4 box bounds plus decoded metadata and actual-byte hashes before writes, and reconcile only missing hashes. Preserve pending state on failure.
Detection: New checkpoints may use a stable pre-generation gallery anchor plus trusted hover; legacy checkpoints without that anchor or canvas-only views must not guess old-video attribution.
Evidence: FlowDeck 0.5.5 has twelve passing regression suites, validates both real 6-second original MP4 containers, and makes no paid submission during import. Mock tests do not establish live provider-preview compatibility or certify unattended bulk video production.

## Update 2026-10-05 (codex)

What: Explicit original-MP4 import can safely complete a legacy unresolved FlowDeck video job even when automatic gallery capture failed.
Why: User-confirmed association supplies provenance missing from old checkpoints; full-pair validation and per-file hash checkpoints reconcile saved results without another paid submission.
Use when: Results exist but recovery sees only posters/canvas. Keep originals, grant only the intended project folder, confirm the pair, import and verify exported state after page reload.
Evidence: Live 0.5.5 logs (14)/(15) show video_committed for two distinct 1280x720 originals, video_import_reconciled with noGeneration true, DONE/completed and generationSubmitted false. Canonical file hashes match originals; all 1,078 historical events are unchanged and no new generation events were appended. Completed state survived refresh.
Boundary: This proves local import/saving/reconciliation, not automatic gallery-preview acquisition, native downloading, unattended bulk production or independently established provider-generation lineage.
Receipt: C:/Users/ALLTRON/HIWstudio/flowdeck-video-upgrade/video-smoke-r01/recovery-live-acceptance-r01.json.

## Update 2026-10-05 (codex)

What: Fresh Flow canvas galleries can remain without decoded video elements even after trusted hover; native original-size download works independently.
Why: Waiting longer for a gallery video element is not a verified acquisition method for this layout, and paid resubmission cannot repair a capture adapter.
Use when: Preserve the submitted checkpoint, recover existing native originals, validate distinct actual-byte hashes and full decoding, and distinguish manual recovery from automatic capture acceptance.
Evidence: FlowDeck 0.5.5 fresh r02 log (18) paused on canvas capture; two native 720p originals were downloaded without regeneration and passed full FFmpeg decode. Focused receipt is HIWstudio/flowdeck-video-upgrade/video-smoke-r02/capture-recovery-r01.json.
Boundary: Project-folder backup copies do not reconcile FlowDeck state; native automatic-download acquisition remains unimplemented and unverified.

## Update 2026-10-05 (codex)

What: A completed Flow video gallery card's native context-menu Download produces the original MP4 without requiring an exposed gallery video element.
Why: Original acquisition is separate from canvas preview rendering; the image-style DOM-source assumption caused the video capture failures.
Use when: Invoke only the verified new card's native action, arm a bound download watch before clicking, await complete original bytes, validate the full pair, then use the granted project-folder writer. Read only the completed download selected by that watch, never arbitrary caller paths.
Evidence: Native context-menu download Animate_character_thinking_quietly_20261005091358.mp4 has SHA256 7c57ded4878667a3a17ec18f2b8376553f2e55941e295194936370758713d531, exactly matching the earlier editor original. FlowDeck 0.5.6 passes all fourteen local suites including late-filename, ambiguity, completion and no-submission tests.
Boundary: Native UI action and source regressions are verified separately; the reloaded extension adapter still requires live Recover videos acceptance. Browser URL-verification stop remains binding and must not be worked around.

## Update 2026-10-05 (codex)

What: Active FlowDeck video runs should reuse the proven image lifecycle: attach, submit once, before/after old-node-and-source exclusion, acquire original media, then close project-folder writes.
Why: Requiring an unchanged historical first-card anchor breaks otherwise valid active runs; canvas previews are not downloadable originals. Persist the exact matched result set before acquisition so partial-save/reload recovery need not rediscover it from unrelated history.
Use when: Extending video automation or simplifying its UI. Keep one Run/Continue action; unresolved submissions route to saving only. Put diagnostic/import tools under Advanced, while retaining paid-action checkpoints, full distinct-byte MP4 validation and user folder consent.
Evidence: FlowDeck 0.5.7 has 15 passing suites including actual detector/capture/orchestrator integration with mocked native acquisition, delayed Download availability, lost folder grant, and interrupted-write/reload recovery; the image detector, schema, folder writer and worker are byte-unchanged from 0.5.6.
Boundary: Offline integration is not live Google Flow acceptance. Old unbound checkpoints still require provenance or explicit original-MP4 import; never infer result ownership from titles or resubmit paid work to recover it.

## Update 2026-10-05 (codex)

What: FlowDeck 0.5.9 separates Continue saving (recover an existing paid submission) from an explicitly confirmed Reset job (abandon the active queue and load a fresh JSON).
Why: Reset must be a human decision, never an automatic response to download/result failure; a subsequent Run spends credits again even when the old provider clip still exists.
Use when: The owner deliberately requests a fresh start. Bind confirmation to jobId, refuse active load/start/generation/save/import/verification/folder-picking, commit a full local job/prompt checkpoint and sanitized log receipt before clearing active state, and retain files, provider media, logs and saveRoot permission.
Safety: Resolve backup and prompt-clear only at IndexedDB transaction completion, not request success. Restore metadata on clear failure; a failed restoration must block Run and report the retained checkpoint. Reset does not cancel Flow or generate. Loading/reloading never auto-runs.
Evidence: 2026-10-05, test_reset_db.js, test_reset_job.js and expanded test_video_import_panel.js; all 18 suites and 15 source syntax checks pass. Same JSON loads fresh after Reset; full backup retains submitted/result/saved-output checkpoints.
Boundary: Local tests do not establish loaded browser version or live native-original acquisition. The user's intentional fresh r04 test preserves the old r03 Flow clip and uses a new output folder; no generation was initiated by the agent.

## Update 2026-10-05 (codex)

What: FlowDeck 0.5.9 live log (21) confirms Reset and correct 6s/16:9/x2 submission, but result detection still pauses on four candidates. User confirms the actual two new videos finished; no original acquisition or commit occurred.
Why: Current video keys combine title and poster source; old-node exclusion uses a runtime WeakSet. Baseline had 8 keyed versus 13 structural cards, and all current oldNode checks were false even for preserved old keys. Remounted formerly unkeyed history can pass both exclusions.
Evidence: Offline current-source simulation with eight keyed/five unkeyed old cards produces four candidates from one new card plus three remounted newly loaded history cards. This proves the code gap, not each real candidate's lineage or four provider generations. The 1128-event log20 prefix is unchanged in log21.
Use when: Fixing gallery result ownership. Include remounted, formerly source-empty history in regression fixtures. Require stable/complete pre-submit provenance; do not assume titles, first two positions, DOM identity or raw poster URLs establish new output ownership.
Recovery: Preserve the current submitted r04 job and existing two clips. Explicit original-MP4 import uses the user's association confirmation, verifies the full distinct pair and saves without another generation. Reset/Run must not become a download-recovery retry.
Boundary: This audit changed no extension code, performed no computer use or generation, and did not inspect the new MP4 bytes. Automatic original-download acceptance remains unestablished.

## Update 2026-10-05 (codex)

What: Normal FlowDeck video production must download/save originals automatically; the user rejects manual MP4 import as a routine workflow.
Why: Reset clears the local queue, not provider media. Old source-empty posters can remount after submission and falsely inflate the new-result census; DOM WeakSets and loaded-only keys are insufficient.
Use when: Prepare a stable complete observable old-video identity inventory before the paid click, persist it, exclude that history, then bind the exact result pair before downloading. Incomplete/duplicate/disappearing unidentified history must block before credits.
Identity: Prefer explicit valid media UUIDs when present; otherwise exact poster URLs minus only known auth parameters. Ignore changing titles/nodes, retain unknown query fields and opaque paths, and use the current verified title for native download matching.
Safety: Reset/fresh load clear temporary actuator tracking but retain Flow clips, files and logs. Do not retroactively invent ownership for ambiguous old submitted checkpoints or auto-resubmit to fix collection.
Evidence: FlowDeck 0.5.10 passes 19 local suites and 15 syntax checks, including 13/15-card lazy/remounted histories, title/signature changes and durable recovery; HIWstudio/flowdeck-video-upgrade/video-smoke-r05/local-verification-r01.json pins tested sources. Native acquisition is mocked, not live-certified.
Boundary: Last inspected log (21) has four candidates with 8 keyed/13 structural old cards; later six candidates are user-reported only. No agent browser operation, new generation or provider deletion was performed for this fix.

## Update 2026-10-06 (codex)

What: The user wants the known-working image-only FlowDeck restored and the video upgrade abandoned; do not reintroduce video features without new authorization.
Why: Automatic-video experiments repeatedly failed and the user explicitly preferred the original image workflow/interface, not further debugging or manual recovery steps.
Use when: Continuing HIW FlowDeck work. Treat the original pre-video 0.4.2 snapshot as the operating baseline, retain native Characters/image references/project-folder saving, and preserve archived video work as history rather than active instructions.
Evidence: Restored all 31 extension files byte-for-byte from FlowDeck/backups/flowdeck-0.4.2-before-video-20261004/flowdeck; five baseline suites and fourteen syntax checks pass. HIWstudio/flowdeck-video-upgrade/rollback-image-only-20261006.json records the verified full 0.5.11 archive and recoverably moved additions.
Boundary: A source rollback does not clear browser storage or select Flow mode. Reload/refresh and load an image JSON through the original replace-job workflow rather than continuing a persisted video queue. No provider media or local media were deleted and no generation occurred.

## Update 2026-10-06 (codex)

What: The user confirmed the restored image pipeline works after selecting Images instead of Video, then explicitly reauthorized video with the same simple workflow.
Why: Keep one queue, trusted reference/prompt/Generate path and folder writer; video differs at the Frames slot, result identity and native original MP4 capture.
Use when: Adding videos without restoring the rejected Advanced/import/reset workflow or binding new jobs to a particular Flow project.
Safety: Persist the current project and complete old-card identity inventory before paid dispatch, then exact results and per-file receipts; Resume only collects that submission.
Recovery: A durable filename/hash write intent recovers a closed file after a reload between file close and DB receipt; partial pairs skip already verified saved members.
Evidence: FlowDeck 0.6.0 passes 11 local suites and 15 source checks; original five image suites pass, panel HTML/CSS and image detector are byte-identical to 0.4.3. The original image r02 output folder contains four distinct JPEGs.
Boundary: Browser/Flow acquisition is simulated in local tests, not live-certified; source changes do not imply provider/download acceptance. Existing clips, originals, files and browser state are retained.
