---
title: image_to_video stops on ZDR when managed_config.toml is missing
tags: grok, video, zdr, throughcut
project: throughcut
agent: Grok
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

Grok Build image_to_video returns: Video generation tools are unavailable under zero data retention (ZDR). To enable, either turn off /privacy mode to disable ZDR or supply a user-hosted storage bucket. On this machine C:\Users\ALLTRON\.grok\managed_config.toml was absent (config.toml exists). Throughcut batch jobs say privacy is already Opt out: report that error and stop. Do not change /privacy and do not retry around it. Still frames from image_gen can still be saved locally.
