---
title: FlowDeck historical video inventory must stay stationary after prompt entry
tags: flowdeck, hiw, video, preflight, scrolling, safety
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: FlowDeck log25 verifies later start-frame identity matches but records no prompt-entry/paid-submission handoff before reload; user reports unwanted scrolling after attachment.
Why: 0.6.0 called a 60-second old-gallery warming loop before TRUSTED_TYPE and repeatedly scrolled historical cards, treating undecoded old poster pixels as missing provenance.
Use when: Fixing reference-to-prompt handoff. Enter the prompt immediately after verified attachment, then make the historical identity snapshot without scrolling/clicking old cards.
Safety: Exact known old media identities can be excluded without decoded pixels; unknown or duplicate identities still block before paid generation. Bound stationary preflight to eight seconds, retain paid submission/write receipts.
Evidence: 0.6.1 passes eleven suites/fifteen syntax checks, including prompt-before-history, zero old-card scrolls, bounded unknown-history failure, unready old UUIDs and thirteen-card remount exclusion; clean-video-r01/log25-audit.json pins the source log hash.
Boundary: The 13-to-15 gallery count is not proof of two extension-generated videos or provider credit usage. This fix used offline source/log tests only, no browser operation, generation or deletion; automatic native-save live acceptance is not established.
