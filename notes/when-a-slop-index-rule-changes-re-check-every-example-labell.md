---
title: When a Slop Index rule changes, re-check every example labelled PASS under the old version
tags: slop-index, course, annotated-examples
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-27
updated: 2026-11-27
---

What: Extending Slop Index AF1 to all copy (v1.1, D-040) made kindbody.com, a PASS example in annotated-examples B, fail overall; it now carries a 'PASS for category B only' note. Why: examples are scored under a rule version, so a rule change can silently falsify them. Use when: changing any scoring rule in the course kit, grep the annotated examples and scorecards for affected PASS labels and score totals.
