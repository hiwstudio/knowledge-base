---
title: Hash every render that shares a filename before review because the same name resolves to different cuts in different folders
tags: all-tron, proos, handoff, renders, verification, provenance, review
project: PRO OS
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: All Tron AL-0005 (AMG C63 rebuild v2) had three plausible review candidates and the
PRO OS handoff pointed at a fourth that does not exist. Hashing all of them against the
receipt's verified SHA-256 c348d6d9... on 2026-11-22 settled it:

  MISSING   channel/channels/all-tron/draft-videos/AL-0005-amg-v8-draft-v2.mp4   <- what the packet says
  MATCH     .../rebuild-v2/render/AL-0005-amg-v8-native-r94-joinfix.mp4          1,061,101,839 bytes
  MATCH     content/CutLab/data/projects/proj_p5te3fyp/media/AL-0005-amg-v8-draft-v2.mp4  (bit-identical copy)
  NO MATCH  .../rebuild-v2/render/AL-0005-amg-v8-draft-v2.mp4                    313,159,995 bytes
  NO MATCH  .../rebuild-v2/render/AL-0005-amg-v8-upload-v1.mp4                   302,891,729 bytes

Why this is a trap: the verified cut does NOT carry the draft-v2 name in the project folder,
and a different unverified 313MB render DOES. An operator following the packet finds the
stated path missing, searches for that filename, lands on the wrong file, and reviews a cut
nobody verified. Nothing errors.

Correction to the 2026-11-22 artifact_correction note in tasks/INDEX.json, which said to copy
the verified file from CutLab's media library into draft-videos before review: no copy was
needed. The verified bytes were already in the project's own rebuild-v2/render/ folder the
whole time, under the joinfix name. The index recorded the CutLab path because that is where
it happened to look first, not because it was the only location.

Use when: a handoff, receipt or task index names a render by path or filename and more than one
file could answer to it. Hash the candidates against the recorded SHA-256 before sending anyone
to watch anything. Size alone is a useful first filter here (the two matching copies were both
exactly 1,061,101,839 bytes) but only the hash is identity. Prefer correcting the packet to
point at the verified bytes where they already live over copying a gigabyte to make a stated
path true.

Related: receipts record the artifact that existed when they were written, and nothing
re-reads them — same root fault as the HIW r01/r03 revision drift and the PRO OS lifecycle
freeze.
