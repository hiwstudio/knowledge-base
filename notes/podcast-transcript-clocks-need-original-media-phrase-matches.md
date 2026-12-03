---
title: Podcast transcript clocks need original media phrase matches before an edit
tags: video, source, timing, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-10-18
updated: 2026-10-18
---

A secondary podcast transcript can locate the right discussion while its timestamps differ substantially from the original YouTube video. Treat those clocks as discovery leads, never a locked EDL. Verify original channel identity, fetch bounded context around phrase anchors, retain the HLS packet-clock origin, and derive actual word timing from that original media. Check every retained full-word edge independently before frame/sample conformance. Do not apply one assumed constant offset across an episode: media variants and inserted sections may make it nonuniform. In Throughcut JRE2404, the job-loss question appeared near secondary02:34 while original HLS-clock ASR located it near9130.6s; original captions were unavailable. The observed mismatch is real; its precise cause was not established. Evidence: channel/channels/throughcut/content/production/jre-2404-elon-income-after-ai/qa/source-asr.json and research/source-range-provenance.json.
