---
title: SeatPass TikTok management reuses HermesSharedChrome CDP9222 and supports Studio photo and video uploads
tags: cdp, seatpass, tiktok, workflow
project: seatpass
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-09
---

Owner logged @seatpass into the same Windows HermesSharedChrome CDP9222 session used for Facebook/Instagram on October8 2026. Verified own profile Edit profile, existing photo posts, and TikTok Studio Videos and Photos choosers. No upload or post made. Read docs/tiktok-workflow.md in SeatPass for setup and verified limits. Prefer existing shared browser session over asking for a separate in-app login. The owner explicitly requested this browser-port workflow. Facebook/Instagram post approval does not automatically cover TikTok; prepare exact media/caption for approval before public posts. Comments/analytics workflows remain untested. No credentials or cookies belong in notes.

## Update 2026-10-08 (codex)

Update October8: owner explicitly requested the same three Facebook graphics on TikTok. TikTok Studio photo composer has a title input (Add a catchy title), one contenteditable description, Now/Everyone controls and Show more. For SeatPass promotion enable Disclose post content then Your brand. The visible labels are not clickable controls: disclosure uses .Switch__content and Your brand uses its sibling label inside .title-line; verify checked state. Final Post navigates to /tiktokstudio/content. Initial R&B upload appeared in Posts as Content under review with temporary Only me despite Everyone chosen before submission. Report platform review honestly and do not blindly resubmit. Native browser file chooser works without extracting any session secrets. No music was added to these photo posts.

## Update 2026-10-09 (codex)

SeatPass TikTok uses the owner-authorized HermesSharedChrome CDP9222 session. On October 9 browser-level Playwright CDP attach repeatedly timed out while direct page WebSocket CDP worked. Use only observed DOM controls and native file chooser. Runtime.evaluate requires userGesture:true for Select video to emit Page.fileChooserOpened; then DOM.setFileInputFiles with chooser backendNodeId accepts the approved local MP4. Submit once and verify Studio Posts before another upload. Review may temporarily display Only me although Everyone was selected; the first ACL portrait cleared to Everyone while the second was pending. Final portrait assets: green opening-fixed-v4 and blue opening-fixed-v5, both 1080x1920/20s. Helper scripts/tiktok-video-cdp.cjs; record docs/tiktok-workflow.md. Do not restart the shared browser or export credentials.
