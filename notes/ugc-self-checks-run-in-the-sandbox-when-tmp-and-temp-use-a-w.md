---
title: UGC self-checks run in the sandbox when TMP and TEMP use a writable workspace directory
tags: ugc, windows, sqlite, sandbox, testing
project: UGC
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: UGC's test_identity.py self-check runs successfully inside the workspace sandbox when both TMP and TEMP point to an existing writable directory inside UGC.
Why: fresh() uses tempfile.mkdtemp then SQLite. The default external temp directory previously led to sqlite3.OperationalError: unable to open database file; a workspace-local temporary directory keeps all test writes within permitted paths.
Use when: running this assert-based UGC suite under a restricted Windows workspace. Set task-scoped TMP/TEMP in the command process before invoking the bundled Python; do not change machine-wide environment settings.
Evidence: 2026-10-13, work/lesley-wallace-style-home-review-2026-10-13/test-tmp used for both variables, Python from the bundled Codex runtime, all 31 tests passed in the sandbox.
