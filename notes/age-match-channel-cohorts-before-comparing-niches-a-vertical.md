---
title: Age-match channel cohorts before comparing niches - a vertical flooded with brand-new channels looks like it has a high failure rate when it is really being scored on infants
tags: research, method, niche-selection, measurement, youtube-api, statistics
project: idea-lab
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

Found while auditing 762 YouTube channels across 6 verticals (idea-lab/audits/business-collapse-2026)
to pick a long-form documentary niche.

The naive comparison "median views of channels founded 2023+" said a new channel in
true-crime or history does ~10x a new channel in business-collapse, and that 40% of new
business channels fail outright vs 0% of history ones. That nearly reversed the niche pick.

The cohorts were not the same age:
  business-collapse   32% of its "new entrants" were founded in 2026 (months old)
  product-failure     31%
  CONTROL-true-crime  13%
  CONTROL-history-doc  0%

A channel founded 2026-04 with 0 subs has not failed, it has not started. The flooded
vertical gets punished twice: once for attracting slop, once because that slop is too young
to have any views.

Age-matched to founded 2023-01..2025-06 (>=12 months of runway), same data:
  gap collapses from 10x to ~1.7x
  business-collapse median 2,070 -> 12,833
  failure rate 40% -> 22%
  product-failure moves to the TOP of the table (23,729 median, 63% clearing 20k)

Rule: when comparing verticals by "how do newcomers do", always report the founding-year
mix of each cohort first, then re-run with a fixed minimum runway. If the age mixes differ
by more than ~15 points the raw comparison is not usable.

Corollary: niches undergoing an AI-slop land grab will always show inflated failure rates
under a naive cut, because the land grab is recent by definition. High slop density is a
real cost (crowded SERP) but it is NOT evidence the format fails.

Related: [[picking-extreme-examples-then-measuring-a-correlation-manufa]],
[[absence-of-search-results-is-not-an-underserved-market-count]],
[[youtube-niche-audits-must-discover-channels-with-search-type]]
