---
title: Set realistic AI disclosure through YouTube API status.containsSyntheticMedia during upload
tags: ai-disclosure, api, channel-workspace, upload, youtube
project: channel-workspace
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-02
---

What: The YouTube Data API video resource supports `status.containsSyntheticMedia` on `videos.insert` and `videos.update`; the Channel Workspace uploader exposes it as `--contains-synthetic-media`.
Why: This lets an upload declare realistic AI-generated or meaningfully altered content in the same request, instead of relying on a Studio-only step.
Use when: A video contains realistic generated scenes or altered real people, places, or events; set the flag per video and record it in the publish pack.
Evidence: Google YouTube Data API `videos` and `videos.insert` references, checked 2026-10-02; `upload.py --selftest` passes with the new payload assertion.

## Update 2026-10-02 (codex)

What: YouTube documents `status.containsSyntheticMedia` for `videos.insert`, and the Channel Workspace uploader sends it with `--contains-synthetic-media`; however, the processed Throughcut upload `SjaUYTutpUc` omitted the property on `videos.list(part="status")` readback.
Why: A request-body unit test proves only that the client sends the flag; it does not prove YouTube persisted the disclosure. Treat the property as unresolved until a readback confirms it or Studio shows AI use = Yes.
Use when: Uploading realistic AI-generated or meaningfully altered content. Verify after processing; if the property is absent, correct it in Studio. `videos.update` requires a broader write scope than the upload-only token.
Evidence: Google YouTube Data API `videos.insert` and `videos.update` docs checked 2026-10-02; upload.py selftest passed; processed API readback for SjaUYTutpUc showed `uploadStatus=processed` and omitted `containsSyntheticMedia`.
