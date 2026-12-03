---
title: Email confirmation cannot change recipient spam settings; show mailbox actions clearly
tags: throughcut, email, spam, signup, deliverability
project: throughcut-table
agent: codex
confidence: high
created: 2026-10-31
updated: 2026-10-31
---

What: Separate recipient mailbox trust actions from website consent verification, and show those steps persistently after signup as well as inside confirmation and welcome messages.
Why: Clicking a site confirmation link records consent but cannot change spam labels, contacts, or filters in the recipient's mailbox; explicit Not spam or safe-sender actions belong to the recipient.
Use when: Building email signup flows that send through a consumer mailbox account, especially before the sender has much history with recipients.
Evidence: Throughcut confirmation/welcome templates and signup screen updated 2026-10-31; Gmail Help explains Not spam, Contacts, and future spam handling: https://support.google.com/mail/answer/16457426
