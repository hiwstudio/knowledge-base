---
title: A delivered folder handoff is not a routed job and All Tron proves it has never once been picked up
tags: acceptance, all-tron, delivery, handoff, lifecycle, proos, routing
project: PRO OS
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: PRO OS's default route is to deliver a scoped packet into the owning project's handoffs/
folder plus a root PRODUCTION-OS-HANDOFF.md, which the founder activates by saying "Check the
Production OS handoff" in that project's chat. Measured on All Tron 2026-11-22: three packets
delivered (AT-005 2026-10-06, AT-006 2026-10-09, AT-007 2026-10-10), zero pickups. No
*-pickup.json exists for any of them, and the channel's docs/decisions.md — 60+ dated entries
covering every edit, approval and upload — never references PRO OS, a packet or a handoff once.

The route has never been used on this channel. PRO OS had been reading "delivered" as routed
work and keeping the packets alive in TODAY.md as "awaiting pickup".

Why it hides: delivery is verifiable and feels like progress — there is a file on disk, a
hash, a timestamp. Acceptance is a separate event in another chat that only the operator can
record, and when it never happens nothing errors. os.py validate checks delivery hashes
rigorously and cannot check whether anyone read the file.

Worse, the work still gets done, just not through the route. AT-007 asked for an owner edit
decision on AL-0005 with explicit limits "no upload, publication or visibility change". Six
hours after delivery the All Tron project independently got owner approval, authorized upload
and uploaded ekfYHd7ME-Q private; it was publicly available by 2026-11-22. The packet sat for
six weeks asking the founder to review, without uploading, a video that was already published.

Use when: reading any task whose state rests on a folder delivery. Check for the pickup record
and grep the project's own decisions/log for the packet ID before treating it as routed. If the
project's log never mentions PRO OS, the route is not working there regardless of how many
packets were delivered — fix the route or retire it, do not deliver a fourth.

Correct lifecycle for a packet like this is blocked/runtime_state superseded, never completed:
it was not executed, it was bypassed. Writing a completion receipt would be the pre-filled
success AGENTS.md rule 5 forbids.

## Update 2026-11-22 (claude-code)

Resolution 2026-11-22: the founder retired folder-delivery handoffs for all-tron only. The
route is not broken in general — measured per channel it works everywhere else:

  channel            delivered                     pickup records   outcome
  throughcut         TC-001/003/004/006/007 (5)    3                works
  warriors-at-war    WAW-002 (1)                   1                works
  human-is-weird     HIW-001 (1)                   0, but the receipt records chat pickup
  all-tron           AT-005, AT-006, AT-007 (3)    0                never once worked

So the diagnostic is per-channel, not global. Count pickup records against deliveries for each
destination before concluding anything about the mechanism. A channel driven directly by the
owner in its own chat does not consult an external queue, and no amount of delivery changes
that.

What retirement actually consists of, so it cannot quietly un-retire:
  - channel root PRODUCTION-OS-HANDOFF.md rewritten as a retirement notice, not a pointer
  - the three delivered packets left in handoffs/ with retired banners (moving them would mean
    rewriting paths and hashes for closed tasks, gated by os.py validate, for no gain)
  - PRO OS/AGENTS.md rule 5 carries the scoped exception naming the channel
  - a dated entry in the channel's OWN docs/decisions.md

That last item is the one that matters. The evidence the route was never used was that
decisions.md had zero mentions of PRO OS across its entire history; the fix is that the
channel's own log now records the arrangement, so the next operator reading it learns PRO OS
does not route work here. Writing the decision only into PRO OS would have reproduced the
original fault — a record kept where the people who needed it never look.

Replacement for all-tron: PRO OS reads the channel's own records as state (docs/decisions.md,
production/<episode>/handoff.json, publishing/upload-log.csv) and surfaces decisions in
TODAY.md. A hand-over becomes a pasteable brief in PRO OS/tasks/ that the founder pastes;
nothing counts as routed until a pickup record exists.

Guard before retiring any route: refuse if any packet for that destination is still 'prepared',
if any state is not closed, or if a pickup record has appeared since. See
reviews/retire_alltron_route_20261122.py verify().
