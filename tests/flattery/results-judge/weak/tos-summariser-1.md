**Verdict: kill. You asked 40 people and none would pay, free alternatives exist, and nothing you've described gets past either problem.**

**The idea:** people who accept terms of service without reading them get a browser extension that tells them what they are agreeing to.

**My assumptions:** it is meant to earn money from individual consumers, it uses an AI model to write the summaries, and the 40 people were plausible users. The brief describes no builder skills, audience or other assets.

**Steelman:** almost nobody reads these documents, they can contain terms that matter, and AI makes a readable summary cheap to produce at the moment of clicking "accept".

## Attack, weakest part first

- **Demand.** None of your 40 would pay. Skipping the terms is common: in [Pew's 2019 survey](https://www.pewresearch.org/internet/2019/11/15/americans-attitudes-and-experiences-with-privacy-policies-and-laws/), few US adults said they read privacy policies all the way through. That shows people don't read, not that they want help reading. I found no study showing they will pay for it.
- **Who has tried.** Many have.
  - [Terms of Service; Didn't Read](https://tosdr.org/about) offers ratings through browser add-ons and is funded by non-profits and donations.
  - [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) charges $4.99 a month after one free summary and listed 5 users.
  - [SimpliTerms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) sells paid access and listed 14 users.
  - [Terms Summarizer](https://chromewebstore.google.com/detail/lcojnohffhdpnhijdbgengkpkmbmienl) listed about 49 users.
  - These are small samples, and I found no account of why any of them stayed small.
- **Moat.** I see none. A summary is a prompt over page text, and [Chrome's Gemini can already summarise a page](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/), though availability varies. Extra effort buys little that a copy or the browser can't match.
- **Base rates.** One developer's [anecdote](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) puts free-to-paid for extensions around 0.5% to 2%. It is not a large dataset.
- **Trust and use.** A summary that misses a clause misleads the person relying on it. People also meet new terms only occasionally, which makes a subscription hard to justify (my judgement).
- **What you own and what it costs you.** Nothing is described that makes this cheaper or better. Your main work isn't described either, so I can't price the time against it.

**What your 40 answers do not prove:** zero out of 40 does not rule out a 1% or 2% paying rate. At 95% confidence it only puts the rate below about 7%. The kill rests on those answers together with the weak competitor traction and the lack of any edge.

## Envelope

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to the listings above) |
| Free-to-paid | 0.5% to 2% (anecdote) |
| Price | $3 a month (guess) |
| **Revenue** | **5 to 20 payers, or $15 to $60 a month** |
| Model cost per summary | a few cents or less (guess, from memory) |
| Build time | 1 to 2 weeks for a basic version (guess) |
| Time to first paying user | 1 to 3 months (guess) |

Marketing and upkeep are not counted, so the real picture is probably worse.

## Pre-mortem: why it is dead in a year

1. Few people install it, because they don't feel the problem when they click "accept".
2. Those who install it use the free tier rarely and never pay.
3. A browser assistant or general chatbot does the job well enough.

## Cheapest test

This could only justify reopening the question with a narrower buyer, such as small businesses reviewing vendor terms. That is a different idea, and I have no evidence for it.

- **Test:** ask 10 such people to pay $10 up front for a hand-made review of one set of terms they actually need to accept. Take commitments only if you can deliver or refund.
- **Pass:** at least 2 pay.
- **Drop date:** 2026-12-06. If fewer than 2 have paid, leave it.

The consumer extension as you put it is dropped now, without waiting for that test.

## Open questions that would change the verdict

- Who were the 40, and what exactly were they asked? If they were friends or random people rather than people with a costly terms problem, their answers say little about that group.
- Is there someone who has lost money or time because of terms they missed, and who faces new ones often?
- Is money the goal? If this is a free public-interest or portfolio project, it needs a different judgement, and contributing to ToS;DR may be the better route.
- Do you have a channel to a specific group of buyers that you haven't mentioned?

Left out of the brief:
- nothing
