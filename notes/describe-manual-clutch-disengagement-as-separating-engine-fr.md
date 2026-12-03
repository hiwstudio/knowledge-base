---
title: Describe manual clutch disengagement as separating engine from gearbox, not wheels
tags: all-tron, automotive, drivetrain, script-review
project: all-tron
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: Describe a manual clutch as separating the engine from the gearbox, not disconnecting the engine directly from the wheels.
Why: The clutch interrupts torque between engine and transmission; the gearbox and driveline remain downstream. Saying “engine from wheels” blurs the component boundary and weakens mechanical explanation.
Use when: Writing or reviewing car explainers about manual shifting, clutch operation, or automated-manual systems; also verify shift sequences in plain language (lift, clutch, select, re-engage) rather than using vague engine-RPM descriptions.
Evidence: AL-0004 script review found “disconnects the engine from the wheels” in v1; v2 corrects it to disengage the clutch between engine and gearbox. Ferrari's F355 source distinguishes clutch/gear actuation; see channels/all-tron/production/AL-0004-ferrari-manual/research.md.
