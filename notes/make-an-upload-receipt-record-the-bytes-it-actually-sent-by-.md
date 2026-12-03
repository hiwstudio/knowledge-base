---
title: Make an upload receipt record the bytes it actually sent by hashing the media object, not the path the caller passed
tags: youtube, publishing, provenance, receipts, upload, channel-workspace
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: closed the provenance gap found on 2026-11-22 (2 of ~384 logged uploads tied a published
video to specific bytes). One convention now, in `channel/AGENTS.md` rule 4a: filename
`youtube-upload-receipt.json` everywhere, schema `youtube-upload-receipt/1`, keeping All Tron's
`approved_sha256` / `uploaded_sha256` names. Throughcut's `youtube-upload-response.json` is
legacy — read, never written.

The part that matters mechanically: `workspace/integrations/youtube/upload.py` now owns the
receipt, and `media_identity(media)` hashes `media.stream()` — the `MediaFileUpload` object
handed to `videos.insert` — instead of trusting a path or digest from the caller. The path for
`upload_file` comes from `json.loads(media.to_json())["_filename"]`. Two things make this safe
on googleapiclient: `MediaFileUpload.getbytes()` seeks per chunk, so reading the stream for a
hash does not disturb a resumable upload (rewind anyway), and `media.size()` is the byte count.
On Windows a selftest must `media.stream().close()` or `TemporaryDirectory` cleanup raises
WinError 32.

Why hash off the object rather than the argument: the only receipt in the workspace with both
hashes (All Tron AL-0005) shows them differing — approved master c348d6d9..., 1,061,101,839
bytes; uploaded 684a6516..., 302,891,729 bytes, a delivery encode. A caller that passes "the
approved hash" as the uploaded hash would have recorded a file that was never sent, which is
worse than recording nothing. So `check_provenance()` refuses *before* the insert when the
uploaded hash differs from `--approved-sha256` and no `--derivation-note` explains why.

Order: write the receipt immediately after `videos.insert` returns and before the thumbnail set
and the log append. A thumbnail or log failure then costs a step, not the file's identity. All
Tron's per-episode scripts already did this; it is now the shared default.

Snapshot discipline: `status.privacyStatus` in a stored insert response is not current state —
four All Tron receipts say `private` and all four videos were public on 2026-11-22. The raw
response stays untouched under `response`, and the receipt adds `privacy_at_insert` plus a
`privacy_note` saying current visibility needs a fresh `videos.list(part='status')` read.

Two naming traps worth remembering. Searching for one receipt filename finds none of the other
convention's files, so "no records exist" was wrong twice over — any coverage check must read
every known name. And the Warriors at War `upload-log.csv` has a UTF-8 BOM, so `csv.DictReader`
needs `encoding='utf-8-sig'` or the `date` key never matches.

Coverage, not backfill: `py workspace/integrations/youtube/receipt-coverage.py [<slug>]` reports
per channel how many logged uploads have a record and how many name the uploaded bytes. It
counts only a hash of what was sent — an `approved_sha256` alone does not count, exactly because
of AL-0005. Today: all-tron 15/4/1, throughcut 28/23/1, recap-lab 50/0/0, warriors-at-war
289/0/0, human-is-weird 1/0/0 → 2 of 383. The ~380 past gaps were deliberately left as gaps; the
files may no longer exist and a guessed hash is worse than a recorded absence.

Related: [[almost-no-published-video-in-the-workspace-can-be-tied-to-the]],
[[a-platform-receipt-captured-at-upload-time-does-not-prove-a-]],
[[hash-every-render-that-shares-a-filename-before-review-becau]].
