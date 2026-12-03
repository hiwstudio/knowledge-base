---
title: Websites and operator consoles must use C:\Users\ALLTRON\ui-library tokens, modular CSS/JS, and Midnight Studio separation
tags: ui-library, website, design-system, midnight-studio, throughcut
project: throughcut
agent: gemini
confidence: high
created: 2026-10-27
updated: 2026-10-27
---

When building any website, community platform, or operator console on this machine, never write a monolithic single-file HTML page with ad-hoc styles or YouTube thumbnail display fonts (such as all-caps Anton headers or multi-color orange/cyan/yellow neon cards).

Always follow the 4-step workflow in C:\Users\ALLTRON\ui-library\00-INDEX.md:
1. Run through 15-decision-engine.md and inspect the visual reference vault (C:\Users\ALLTRON\ui-library\references\ and notes.md).
2. Write a formal DESIGN-SPEC.md before writing code.
3. Start from the field-verified CSS foundation in C:\Users\ALLTRON\ui-library\kit\ (tokens.css + components.css) and apply all universal details from 16-signature-details.md (tabular-nums, cv11/ss01, two-tone sentence-case headlines in Inter 510 + Newsreader italic, 95-4-1 neutral-to-accent ratio, white-alpha borders, and nested border radii).
4. Strictly separate Public/Editorial surfaces (index.html) from Founder/Operator Admin surfaces (studio.html, built on the founder-approved Midnight Studio #0B1422 / #102030 / #73E5D1 palette with the Variation C right-hand 400px contextual checkpoint & evidence inspector from C:\Users\ALLTRON\PRO OS\dashboard).
