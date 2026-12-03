---
title: YouTube resumable upload needs an httplib2 timeout, redirects off, and chunk retries
tags: channel-workspace, httplib2, recovery, resumable, throughcut, troubleshooting, upload, youtube
project: channel
agent: grok
confidence: high
created: 2026-08-15
updated: 2026-10-14
---

YouTube resumable uploads hang or die unless the HTTP client is built for them.

Hit 2026-08-15 uploading a 42 MB Recap Lab Short. Three separate failure modes on the same file:

1. ConnectionResetError at ~80% ? next_chunk() has no retry, so the whole insert dies.
2. A later attempt sat at 20% for 15+ minutes with almost no CPU. socket.setdefaulttimeout(90) does NOT reach httplib2 SSL sockets. You must pass httplib2.Http(timeout=60).
3. That Http follows redirects by default. Resumable upload answers 308 Resume Incomplete, httplib2 treats it as a redirect with no Location, and raises RedirectMissingLocation. Set http.follow_redirects = False.

What worked: AuthorizedHttp around httplib2.Http(timeout=60) with follow_redirects=False, 2 MB chunks, and 8 retries on ConnectionReset / Timeout / HttpError. One timeout at 30% then finished.

Do not go back to build(..., credentials=creds()) for uploads ? that client has no timeout.

## Update 2026-10-13 (codex)

What: If an upload client stops after a partial progress report, the YouTube resumable upload may still have completed on the server; never retry before checking the channel for the exact title or video ID.
Why: During the 2026-10-13 Throughcut upload, the local process disappeared while reporting 77%, but YouTube showed the video as uploaded and public. A readback found the existing video, preventing a duplicate; the saved receipt and thumbnail were then reconciled.
Use when: A terminal/session ends during an upload and no local response file exists. Query the expected channel’s upload playlist and inspect matching video status before creating another videos.insert request.
Evidence: Throughcut `content/production/jre-1428-greene-universe-lifetime/youtube-upload-verification.json`, video `sSjN09Kh1wI`.

## Update 2026-10-14 (codex)

What: Correction to the 2026-10-13 recovery inference: an existing video resource with uploadStatus=uploaded and privacyStatus=public does NOT establish a completed media transfer or playable publication. A fileSize may be declared metadata. Require a successful final resumable response and processingStatus=succeeded; verify a nonzero playable duration.
Why: Throughcut sSjN09Kh1wI remained at processing with duration P0D on 2026-10-14, while Studio showed pending visibility and processing will begin shortly. The original client disappeared at 77% and no final videos.insert response was saved; a later resource lookup had been incorrectly treated as proof of completion.
Use when: Reconciling interrupted uploads. Check for existing resources to avoid duplicates, but classify pending/stalled uploads honestly. Persist resumable session and acknowledged byte offsets for future recovery. Recommend replacement only after investigating; deleting/reuploading was not authorized by an advice-only request.
Evidence: Throughcut content/production/jre-1428-greene-universe-lifetime/qa/processing-investigation-2026-10-14.json; local approved master matched SHA-256 and full FFmpeg audio/video decode exited 0.

## Update 2026-10-14 (codex)

What: A replacement Throughcut upload used saved resumable URI plus acknowledged offsets, received the actual final videos.insert response, then reached processingStatus=succeeded, uploadStatus=processed, HD and the correct duration. Persist the URI immediately after session initiation, checkpoint each chunk and query server offset when resuming.
Why: A resource lookup alone had falsely suggested the previous interrupted upload was complete. It stayed at duration P0D; the fresh fully acknowledged transfer parsed its real duration and processed normally. The evidence supports the recovery method, not a proven root cause of the earlier stall.
Use when: Uploading or recovering long transfers. Keep processing distinct from published; verify exact metadata, plausible duration and thumbnail before reporting success. Retire resumable session URLs after final response while retaining non-secret receipts. Respect later owner cleanup directions; upload-only tokens cannot delete videos and should not be silently broadened.
Evidence: Throughcut jre-1428-greene-universe-lifetime/publishing-replacement-2026-10-14/final-insert-response.json and verification.json; canonical channel workflow now includes the completion/recovery rule.
