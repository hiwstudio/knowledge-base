---
title: A dedupe script that treats protected paths as the survivor will delete the real master, so always keep the best-ranked unprotected copy too
tags: dedupe, data-loss, scripting, cleanup, gotcha, verification
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-28
updated: 2026-11-28
---

What: On 2026-11-28, deduplicating C:\Users\ALLTRON from a hash ledger (456 confirmed
identical sets), the first dry run queued BOTH of these for deletion:

  channel\channels\all-tron\completed-videos\all-tron-al-0005-amg-v8-final.mp4   (the master)
  channel\channels\all-tron\production\AL-0005-amg-v8\rebuild-v2\render\...-r94-joinfix.mp4

The logic was: "if a group contains a protected path, delete every unprotected copy."
content\CutLab\data\...\media held a third copy and was on the protected list (project files
may reference it), so the rule deleted the published master and its duplicate, leaving the
finished video existing only as CutLab project media. The same flaw hit AL-0006 and AL-0004.
Caught only because the run was a dry run first.

Why: "protected" and "canonical" are different properties. Protecting a path means do-not-
delete, NOT this-is-the-copy-to-keep. A path can be protected for an unrelated reason (an app
references it, it is OS-managed, elevation needed) while being the worst candidate to rely on.

Use when: writing any dedupe, prune or cleanup script that picks a survivor per group.

  - Treat protected paths as EXCLUDED from the decision entirely: neither delete-candidate
    nor keep-candidate. Then rank the remaining copies and always keep the top one.
  - Guard: `if ($free.Count -lt 2) { continue }` -- never act on a group where fewer than two
    unprotected copies exist.
  - Put the authoritative location (here \completed-videos\) on the protected list too, so it
    can never be deleted whatever the ranking says.
  - ALWAYS dry-run and read the largest-deletions list by eye before applying. A grep of the
    delete list for the master-location pattern is a cheap post-condition check.
  - Verify the masters still exist after applying, by path and size.
  - Related trap in the same job: a path exclusion written as '*\name\*' does not match the
    directory itself ('C:\...\name' has no trailing separator), so an intended exclusion of a
    live tool's .venv silently failed. Test exclusions against the actual candidate list, not
    by reading the pattern.
