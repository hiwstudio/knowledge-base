---
title: SeatPass legacy social templates force comparisons while native graphics can show exact asking prices
tags: seatpass, graphics, render, pricing
project: seatpass
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: The legacy Hermes availability/scarcity templates force typical-price/discount fields; inspect them before using them for exact current asking-price artwork. Daily native designs can reuse the existing isolated Remotion entry, fonts and blue/navy/mint tokens without changing the external kit.
Why: A template payload alone cannot remove the unconditional percentage and comparison copy. The brand markdown also still describes amber, while the actual Tailwind/source tokens are blue/navy/mint.
Use when: Designing current SeatPass graphics from live public listings without a verified comparison price. Keep images and paired captions in renderedcards, and verify dates with organizers.
Evidence: templates/availability.html and scarcity.html in the Hermes SeatPass render kit; tailwind.config.ts; production/remotion-app/src/SeatPassDailyGraphics_2026_10_06.tsx and renderedcards/2026-10-06-design-notes.md. Three native square renders passed visual QA and isolated lint/typecheck on 2026-10-06.
