---
title: A segment cache keyed on existence alone never repairs a truncated file - a killed render poisons every later run with moov atom not found
tags: mixfix, ffmpeg, caching, render, bugfix, resume
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

MixFix's `_segment()` and `render_fix`'s `base_piece()` both skipped any output that
already existed. The name is content-keyed (a sha1 of the visual, duration and geometry),
and a comment said that made the skip "safe" — but content-keying only protects against
STALE content, never against an INCOMPLETE write.

A render killed mid-write (closed session, Ctrl-C, OOM) leaves a truncated mp4 at the
FINAL path. Every later run then sees it, skips it, and ffmpeg dies:

    [mov,mp4,m4a,3gp,3g2,mj2] moov atom not found
    Impossible to open '...assembly/segments/base_000_80afe13d115d.mp4'
    Error opening input files: Invalid data found when processing input

The cache could never repair itself: the only exit was to find and delete the file by
hand, and the error names the segment, not the cause.

The real file was 7,864,368 bytes — not empty, not zero-length. A size check does not
catch this. Only decoding does.

Fix: validate at the guard rather than write atomically. `_usable(p)` ffprobes the file,
returns False if it will not decode, and UNLINKS it on the way out so the next line
re-renders it. Chosen over a temp-file-plus-rename because atomic writes only prevent
FUTURE corruption — files already on disk from earlier crashes would still be skipped
forever. Validation fixes both, in two edited lines instead of seven.

    if _usable(out):   # content-keyed name, verified file
        return

Cost is one ffprobe per cached segment on resume, milliseconds against an encode that
costs minutes.

Generalises: any resume cache whose guard is `if path.exists()` has this bug wherever the
writer can be interrupted. The guard has to answer "is this file USABLE", not "is this
file THERE". Test lives in tests/test_phase4.py:
test_usable_rejects_and_removes_a_truncated_segment.
