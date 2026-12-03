---
title: Never rewrite a data file in place with open('w') — write a temp file, assert on it, then move it over
tags: files, safety, python, csv, data-loss
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-08-07
updated: 2026-08-07
---

What happened: filtering bad rows out of `channels/recap-lab/analytics/analytics-log.csv` with
`p.open("w")` + `csv.DictWriter.writerows()` truncated the file the moment it opened, then raised
`ValueError: dict contains fields not in fieldnames: None` on a hand-written row that had an extra
comma. Result: 57 rows destroyed, header plus five lines left. No git (the channel workspace is not
a repo), no shadow copies without admin.

The rule: **never open a data file in "w" mode.** Write the new content to a temp path, assert on it
(row count, column count), then `shutil.move` it over the original. The move is atomic; a crash
mid-write leaves the original untouched. This is the pattern the recovery script itself used.

Second lesson: the crash was caused by real-world data being messier than the schema — a hand-typed
row with an unquoted comma parses to a `None` key. Any script that rewrites human-maintained files
must tolerate that, not assume its own schema.

Recovery worked only because the file's contents had been printed earlier in the same session and
because `publishing/upload-log.csv` independently recorded every publish. Two sources of the same
facts is what made it recoverable — the five rows recorded in neither were unrecoverable.

Applies to every workspace file this integration touches: analytics-log.csv, upload-log.csv,
queue.md, comments-inbox.md. `comments.py` regenerates its file wholesale and should get the same
temp-then-move treatment.
