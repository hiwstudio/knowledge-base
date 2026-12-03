---
title: Throughcut comment replies use a separate API grant rather than browser automation
tags: throughcut, youtube, comments, oauth, user-preference
project: Throughcut
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: Throughcut owner wants comment replies through the YouTube API and explicitly rejected computer use for the comment task. Treat reactions separately; never claim likes/hearts were applied by the reply-only adapter.
Why: Throughcut’s read/analytics and upload-only grants do not permit comments.insert: the existing upload grant returned HTTP403 insufficientPermissions. Other channels use their own separate reply token, which must not be substituted for Throughcut credentials.
Use when: Managing Throughcut comments. Use a separate channel-verified youtube.force-ssl comment grant, with human Google consent; preserve the narrow read/upload tokens. Check complete existing replies before posting, answer as the channel rather than an interviewee, and record actual receipts to avoid duplicates.
Evidence: Direct owner instruction 2026-10-14 and social/api-reply-access-check-2026-10-14.json; social/README.md documents the API workflow.
