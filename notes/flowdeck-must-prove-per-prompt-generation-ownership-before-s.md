---
title: FlowDeck must prove per-prompt generation ownership before saving batch videos
tags: flowdeck, video, identity, batch, recovery
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: FlowDeck Video must establish ownership of each prompt's generated clips before capture; an unfamiliar completed gallery card is not evidence of a new output.
Why: flowdeck-video-log (4).json records three x1 prompts as 1, 2 and 4 results. All seven actual MP4 files match their receipts, but there are only four distinct hashes; earlier clips were saved again under later prompts. The active-run missing-history guard only ran after a document change. Redacted aliases do not prove the exact rotation/remount trigger.
Use when: Observe explicit generation progress before Generate and follow rendering-to-completion under the submission token. Generic player spinners, shared start-frame posters, nested reference IDs, static DOM nodes, gallery position and a shared generation/batch ID are not individual result identity. Reconnect removed components only through exact media aliases; require explicit recovery when provenance is lost.
Recovery: Version 1.0.4 adds Replace clips on saved prompt rows. Explicitly selected existing clips replace the active receipts while previous metadata/files and the paid submission survive. Fresh cache IDs prevent rejected/archived bytes from returning. Wrong untrusted legacy assignments cannot veto the owner's corrected selection. Known duplicate sources are rejected before download; duplicate saved hashes before writing; native actions are scoped to the selected video menu.
Evidence: C:/Users/ALLTRON/FlowDeck/flowdeck-video/verification-1.0.4.json; ten JavaScript files parse, manifest parses, all 31 image-extension hashes unchanged. Unit suites were not run or changed for this request. Rendering trace, multi-prompt attribution, replacement UI and scoped native exports still require an owner-run live check. No Computer Use or agent-submitted paid generation.
