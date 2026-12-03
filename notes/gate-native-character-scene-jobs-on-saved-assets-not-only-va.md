---
title: Gate native Character scene jobs on saved assets, not only valid JSON
tags: flowdeck, hiw, native-characters, handoff
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-02
---

What: A FlowDeck native-character scene JSON can pass schema validation while being impossible to run because the named Flow asset has not been created. Treat schema validity and runtime asset readiness as separate gates.
Why: The Mara v2 scene test was loaded before Mara v2 existed. The live panel reported: Expected one saved Character named "Mara v2" in this Flow project; found 0. It paused with zero completed and three remaining, under the generic actuator_broken classification.
Use when: Handing off native Character jobs. Link the reference-generation job first, clearly mark scene JSON as blocked until the named asset is saved, and do not imply an image-generation JSON creates a native Character.
Evidence: 2026-10-02 live FlowDeck panel for hiw-b4-native-mara-face-test-v2; preparation metadata still had characterId null. 03-mara-face-reference-v2.json uses existing Mara to generate the portrait; 04-native-mara-face-test-v2.json requires saved Mara v2.
