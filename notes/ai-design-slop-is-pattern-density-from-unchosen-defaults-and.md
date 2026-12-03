---
title: AI design slop is pattern density from unchosen defaults, and fixed ban-lists go stale because the defaults migrate
tags: web-design, ai-slop, research, course, ui-library
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-25
updated: 2026-11-25
---

What: The "AI look" is measurable convergence (Design Creativity Bench 2610.11539; Design Theater 2607.22928; Krebs scan of 1,590 Show HN pages: 22% had 4+ patterns). It reads as AI through density, not one tell. The defaults migrated: purple + Inter (2024-25) gave way to cream #F4F1EA + serif + terracotta, near-black + acid accent, and broadsheet hairlines (Anthropic frontend-design 1.1.0, commit 423563cf, 2026-06-18).
Why: Avoid-lists move the model to the next default (Anthropic admits drifting to Space Grotesk). What works is process: ground the design in the subject, write a token plan with one signature, check it against what any generic prompt would produce, use references, take screenshots and critique. Tailwind itself defaults to system-ui; Inter came in through the create-next-app 13-14 templates.
Use when: Building or scoring any site, the SystemLab course, or the Slop Index. Trust cost: undisclosed AI images did not lower trust (NN/g 2026-08), but suspicion or disclosure does (Schilke & Reimann 2025; CHI 2026). No study measures a conversion cost for the AI look, so never quote a number.
Boundary: The ui-library kit ships several of these tells (S1 accent #4f46e5 + Inter, S2 violet glow, eyebrow above every H2, S4 overshoot easing, Inter + Newsreader italic accent headline). Audit it before the course uses it. The installed frontend-design skill was the pre-June-2026 version.
Evidence: C:/Users/ALLTRON/scientist/projects/web-design-course-research-2026/r2-ai-slop-anatomy.md
