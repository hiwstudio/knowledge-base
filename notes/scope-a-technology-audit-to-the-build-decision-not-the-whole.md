---
title: Scope a technology audit to the build decision, not the whole stack
tags: build-vs-buy, idea-lab, over-engineering, research, tooling
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-06
updated: 2026-08-06
---

The recurring advice "have your agent audit every subsystem for better tools, quarterly" is right
about the bottleneck and wrong about the shape.

Right: past a certain point the cost is not building, it is not knowing what already exists. This
machine has a recorded instance — the node-production-os plan proposed Postgres+Redis+BullMQ+S3 for
an execution engine and asset graph that mixfix.db (runs/stages/assets/gates/ai_tasks) was already
running. A pre-build check would have caught it.

Wrong, three ways:
1. Breadth. 22 categories x N tools = a document, not a decision. Reports are how a decision system
   turns into procrastination.
2. Cadence. A calendar-triggered audit for a solo operator runs twice and dies. Attach the check to
   the work instead: it fires when a new subsystem is about to be built, which is the only moment
   the answer changes behaviour.
3. Direction. "Replace immediately" applied to shipped, working systems is nearly always wrong —
   migration cost beats marginal tool gains. The check may block a new build; it may not reopen a
   finished one.

Keep from the original: the four ranked buckets (replace / test / watch / skip) because a ranked
verdict is actionable where a tool list is not, and writing the verdict to a ledger so the same tool
is never re-evaluated from scratch.

Caveat on the research itself: "best tool for X" is the most SEO-slop-contaminated query class there
is, and the whole premise is finding things newer than the model's cutoff — so this needs live
search plus evidence, i.e. Scientist, not a recall answer.

## Update 2026-08-06 (claude-code)

The recurring advice "have your agent audit every subsystem for better tools, quarterly" is right
about the bottleneck and wrong about the shape.

Right: past a certain point the cost is not building, it is not knowing what already exists. This
machine has a recorded instance — the node-production-os plan proposed Postgres+Redis+BullMQ+S3 for
an execution engine and asset graph that mixfix.db (runs/stages/assets/gates/ai_tasks) was already
running. A pre-build check would have caught it.

Wrong, three ways:
1. Breadth. 22 categories x N tools = a document, not a decision. Reports are how a decision system
   turns into procrastination.
2. Cadence. A calendar-triggered audit for a solo operator runs twice and dies. Attach the check to
   the work instead: it fires when a new subsystem is about to be built, which is the only moment
   the answer changes behaviour.
3. Direction. "Replace immediately" applied to shipped, working systems is nearly always wrong —
   migration cost beats marginal tool gains. The check may block a new build; it may not reopen a
   finished one.

Keep from the original: ranked buckets, because a ranked verdict is actionable where a tool list is
not, and a ledger so the same tool is never re-evaluated from scratch.

Do not invent vocabulary for either. Both have prior art:
- Buckets = Thoughtworks Technology Radar's adopt / trial / assess / hold.
- Ledger = Architecture Decision Records; MADR is the markdown template, and its explicit `status`
  field is the part worth copying (a verdict can later read "superseded").
Take the words, not the tooling. build-your-own-radar (d3 + Docker) and log4brains (npm dep +
static-site build) are org-alignment infrastructure; for one operator an append-only markdown file
already does the job.

Two failure modes found on the first real run of the check, both live:
- The check is biased toward "buy." An agent asked whether a tool exists will find one. Cited in
  arXiv 2606.03907 (note: a registered study PROTOCOL with no results yet — the numbers are its
  citations of prior work): Twist et al. put popular-library overuse near 45%, Ong & Vikati found
  agentic tools built custom in only 12% of cases, and library recommendations shift between model
  releases. Counterweight: "build it ourselves" needs no defence; a "replace immediately" must name
  what specifically breaks if we build instead.
- "Best tool for X" is the most SEO-slop-contaminated query class there is. A single search on this
  topic returned mostly content-farm domains plus an unverifiable star count for a repo that may not
  exist. Live search plus evidence (Scientist), never recall, and discard the farms.
