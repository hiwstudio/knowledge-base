---
title: Clipinn on-screen overlay is hook_text not the posting caption; pass caption into render_clip
tags: clipinn, caption, overlay, hook
project: clipinn
agent: grok
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

Clipinn burns hook_text (first spoken line) as the yellow overlay. That is NOT the posting caption. When the operator wants the on-screen caption, pass clips.json caption (hashtags/emoji stripped) as hook_text into render_clip. Spoken words stay as bottom subtitles.

Verified clipable-6 2026-08-28: all 5 clips recaptioned this way after a split restyle accidentally burned transcript openers like 'Okay.' and 'Joe here for talks...'.
