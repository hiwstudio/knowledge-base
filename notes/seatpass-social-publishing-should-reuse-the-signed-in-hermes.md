---
title: SeatPass social publishing should reuse the signed-in HermesSharedChrome browser port before requesting login
tags: seatpass, facebook, instagram, cdp, workflow
project: seatpass
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-08
---

For SeatPass social publishing, use the existing Windows Chrome HermesSharedChrome profile with remote debugging port9222, as documented in skills/seatpass-facebook-post/SKILL.md. The owner explicitly corrected a request to sign in to the in-app browser: its separate session was logged out while HermesSharedChrome remained authenticated. Check/start the documented profile before asking for sign-in. Business Suite asset1161918360338752 composer defaults to SeatPass and seatpass1; preserve both for photo posts. Use filechooser events for Add photo/video (there may be no file input in DOM), then the visible contenteditable editor. Verify each approved caption in Published with Crossposted / SeatPass, seatpass1 before retrying. Current generic publish-with-image script uses Facebook-only page composer and an outdated verify asset default, so it is unsuitable for cross-posting without correction. No login credentials or cookies should be copied into notes.
