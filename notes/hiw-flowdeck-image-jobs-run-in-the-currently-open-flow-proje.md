---
title: HIW FlowDeck image jobs run in the currently open Flow project
tags: flowdeck, hiw, images, project-portability, user-preference
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: HIW FlowDeck image jobs must run in whichever Google Flow project the user currently has open, not require a job-bound project ID.
Why: The user explicitly wants portable reference-upload, prompt, generate, wait and save behavior. A fixed project-ID gate blocked the image acceptance test before generation and is not part of the desired workflow.
Use when: Creating/maintaining image jobs. Omit project binding for local image references; accept legacy flowProjectId as metadata only. Saved native Characters remain project-local assets and must still resolve exactly by name in the current picker, with missing/duplicate names blocked.
Evidence: Image-only FlowDeck 0.4.3 removes the gate and native-character project-ID schema requirement; five suites and fourteen syntax checks pass, including foreign/account-prefixed project URLs and optional-ID native jobs. HIWstudio/flowdeck-image-tests/image-workflow-r01/verification-current-project-r02.json records tested source hashes.
Boundary: Image-only workflow, no video reintroduction, no change to folder saving or reference/character identity checks. Live four-image automatic-save acceptance is not established by local mocks.
