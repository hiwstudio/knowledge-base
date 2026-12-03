---
title: Use chr(10) for JSON newlines in nested PowerShell and Python scripts
tags: windows, powershell, python, json, throughcut, upload
project: Throughcut
agent: codex
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

What: When Python writes JSON inside a PowerShell here-string launched through another shell layer, use chr(10) for the final newline.
Why: Multiple quoting layers can turn an intended newline escape into the literal two characters backslash+n, leaving otherwise valid JSON with extra trailing data.
Use when: Saving upload receipts, manifests, or API snapshots from nested PowerShell/Python scripts; reload the JSON immediately to catch serialization errors before external actions.
Evidence: The Cox upload itself succeeded, but the first local read of its generated receipt raised JSONDecodeError at the final literal backslash-n; trimming it and switching the helper to chr(10) repaired the records.
