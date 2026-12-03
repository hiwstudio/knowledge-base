---
title: Hermes Windows npm extra install fails on npm 11.11.0 engine gap
tags: hermes, windows, npm, node
project: hermes-agent
agent: grok
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

What: Hermes Agent npm install fails on Node 24 / npm 11.11.0 because engines.npm is <11.10.0 || >=11.17.0.
Why: 11.11.0 sits in the excluded gap, so engine-strict npm ci/install dies even though Node 24 satisfies engines.node >=22.22.0. The TUI extra also 404s on private @hermes/ink.
Use when: Hermes installer reports empty npm exit codes for browser tools or ui-tui on Windows.
Evidence: 2026-08-28 npm error EBADENGINE Actual node v24.14.1 npm 11.11.0; ui-tui 404 @hermes/ink@0.0.1. Classic CLI still works; doctor passed.
