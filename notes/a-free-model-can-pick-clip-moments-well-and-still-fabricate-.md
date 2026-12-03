---
title: A free model can pick clip moments well and still fabricate half the titles - score selection and titling as separate quality gates
tags: clipinn, clipable, llm, titles, hallucination, qa, measurement
project: clipable
agent: claude-code
confidence: high
created: 2026-08-26
updated: 2026-08-26
---

Measured 2026-08-26. clipinn + minimax/minimax-m3:free on a BeardMeatsFood Denmark pizza
challenge (10:26, real speech, 273 caption segments, 169 candidates scored).

SELECTION was good. The four chosen moments are defensible clip picks, and every
`hook_text` is a verbatim transcript quote.

TITLES were fabricated in 2 of 4, checked word-by-word against the timing map:

  clip_01 "Famous Author Shows Up To Book Signing... To An Empty Restaurant"
          "author" ABSENT, "book signing" ABSENT. He is a YouTuber joking about
          expecting a crowd. Whole framing invented.
  clip_02 "Reviewer Gets Banned From Denmark For Calling Their Pizza Good"
          "banned" ABSENT. He PRAISED the pizza and nobody banned anyone. The title
          inverts the clip and invents a consequence.
  clip_03 "First Bite of Lebanese Cheesecake Leaves Him Speechless"    -> ACCURATE
  clip_04 "He won a trophy and immediately roasted himself on camera"  -> ACCURATE

The lesson is that these are two different capabilities and one quality bar hides the
other. Scoring is extractive - the model ranks spans that already exist, so it cannot
invent much. Titling is generative and unconstrained, so a cheap model reaches for a
familiar clickbait shape and fills it with facts that were never in the source. A run
that "worked" end to end still produced titles that misrepresent a real person and a
real business.

CONSEQUENCE FOR ANY CLIPPING PRODUCT: never ship generated titles as final. Either
constrain the prompt to the clip's own vocabulary and forbid claims absent from the
transcript, or route titling to a stronger model than selection (titles are ~20 tokens,
so this is the cheapest possible place to spend). Verify by asserting the title's
distinctive nouns appear in the clip's transcript window - that check is mechanical and
caught both failures here in one pass.
