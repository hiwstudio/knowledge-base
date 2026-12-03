---
title: Grok Build reference_to_video saves generated clips inside the originating session
tags: grok, video, oauth, throughcut, artifacts
project: throughcut
agent: codex
confidence: high
supersedes: grok-build-cli-oauth-does-not-provide-grok-imagine-video-gen
created: 2026-10-18
updated: 2026-10-18
---

What: Grok Build CLI1.0.44 on this PC exposes reference_to_video and successfully generates video using the existing OAuth sign-in. Earlier notes saying this CLI cannot make video are superseded by this verified version; no direct Imagine API client or account/privacy/storage change was needed.
Why: The actual tool result returns an absolute artifact path inside the originating .grok/sessions/<cwd>/<session>/videos/ folder; the model's final text may show only videos/1.mp4. A success sentence is not a delivery receipt. Read the selected session's tool_result, copy the exact existing artifact into the production project, and probe the actual non-attached-picture video stream.
Use when: An owner requests Grok CLI motion. Pin an inspected16:9start frame, request x2 alternatives, enable only the built-in video tool and deny shell actions. The Windows sandbox flag is not containment. Preserve account settings. A local session-write permission error is distinct from an account/ZDR storage gate.
Evidence: Throughcut Elon2404 revision-20261018-hybrid/grok/pilot-receipt.json and batch-receipts.json record9actual video tool outputs. The eight1920x1080pinned-frame batch outputs are1280x720 at24fps, about8.04s. A3:2pilot reference produced1168x768 despite the requested16:9; match the start-frame aspect before generation and verify geometry/usable action. Generated outputs also contain AAC/cover art: explicitly map the intended video stream and discard generated audio in a dialogue edit. Inspect alternatives and trim clean action intervals; don't loop or stretch them.
