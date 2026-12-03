---
title: Almost no published video in the workspace can be tied to the approved file it came from because upload records omit the uploaded hash
tags: youtube, publishing, provenance, receipts, verification, channel-workspace, proos
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: surveyed every upload record in the channel workspace on 2026-11-22 against the
publishing logs.

  channel          log rows   upload records   records tying the public video to a file hash
  warriors-at-war  289        0                0
  recap-lab        50         0                0
  throughcut       29         23               1  (one 'master_sha256'; 22 have no hash field)
  all-tron         15         4                1  (AL-0005, and its two hashes DIFFER)
  human-is-weird   1          0                0

So out of ~384 logged uploads, exactly two records connect a published video to specific bytes,
and one of those two records a mismatch.

Naming is inconsistent, which hides the gap: All Tron writes
production/<ep>/**/youtube-upload-receipt.json, Throughcut writes
content/production/<ep>/youtube-upload-response.json. A search for one name finds none of the
other, so "this channel keeps no receipts" is easy to conclude wrongly. Search for
*upload*receipt*, *upload*response* and *publish*receipt* together.

Why it matters: the only case with both hashes recorded shows they are not the same file.
AL-0005 approved c348d6d9... (1,061,101,839 bytes) and uploaded 684a6516... (302,891,729 bytes,
a delivery encode). decisions.md asserts "identical AAC, same 13,921 frames, full-frame SSIM
0.99444, no editorial changes" — plausible, and never independently checked. Everywhere else
the question cannot even be asked.

Also: all four All Tron receipts record privacyStatus private, and all four videos were found
publicly available on 2026-11-22. A receipt's privacy field is a snapshot of the insert
response, never a current fact.

Use when: writing or reviewing any upload step. Record the sha256 and byte size of the exact
file handed to the API, not only the approved master's, plus the video ID and the response.
Two hashes with one name each beats one hash and an assumption. Do not read a receipt's
privacyStatus as current state; re-probe.
