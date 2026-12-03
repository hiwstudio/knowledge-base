---
title: YouTube API readback trims a final description newline
tags: youtube, description, metadata, throughcut
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: YouTube's videos.list readback may remove the final newline from an uploaded description.
Why: The content can be identical even when a byte-for-byte comparison reports a mismatch.
Use when: Verify uploaded descriptions by comparing after trimming terminal whitespace, while still comparing all substantive lines exactly.
Evidence: Sam Altman JRE #2044 readback was 838 characters versus 839 locally; a unified diff was empty after splitlines, and all actual text matched.
