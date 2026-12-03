---
title: SeatPass reply drafting should reuse RepLab while separating live inventory from business knowledge and owner directions
tags: ai, architecture, inventory, replab, seatpass
project: replab
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: RepLab already implements separate buyer threads, human-reviewed profile proposals, OpenRouter drafts, manual copy and mark-as-sent history. Its workspace identity/knowledge are authored strings; it has no live SeatPass inventory connector or per-reply owner-direction input.
Why: Reusing the existing conversation system avoids a redundant dashboard, while keeping live listing facts separate from business policies and buyer text prevents stale or customer-injected claims from becoming quotes.
Use when: Extending the owner's SeatPass reply dashboard. Preserve manual sending and distinguish live catalog facts, approved business knowledge, buyer history and owner directions in the AI context.
Evidence: C:\Users\ALLTRON\stemlab\Replab\src\lib\ai.ts, src\app\ai-actions.ts, AiFlow.tsx; Oct 7 read-only Neon metadata showed seed placeholder SeatPass knowledge. Proposed plan is docs\seatpass-reply-dashboard-plan.md.

## Update 2026-10-07 (codex)

What: The owner asked for a separate SeatPass Reply Desk, so the new app lives in SeatPass/workspaces/seatpass-reply-desk and preserves the original RepLab app and Neon database.
Why: Reusing RepLab's paste/draft/edit/copy/sent workflow did not require changing its live tables or retaining its anonymous default-account fallback.
Use when: Maintaining buyer replies: keep whitelisted live public inventory, editable approved policies, buyer memory and owner directions as distinct context. Quotes must never use the website's sample-data fallback.
Evidence: Standalone lint/typecheck/build and seven behavioral tests passed; seventeen fixture browser checks passed; public catalog read returned 36 active upcoming listings. Owner production database starts empty.
