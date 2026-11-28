**Verdict: kill it as a business.** The test below is its one chance to change that.

**The idea:** people who click "I agree" without reading get a browser extension that summarises the terms and flags risky clauses, so they can decide with some idea of what they're accepting.

**My assumptions:** it's a consumer extension, it uses an LLM, you want it to earn money, you built it alone in your spare time, and it more or less runs. I found no files in the working directory, so I haven't seen your code.

**Steelman:** nobody reads these documents, some contain terms that matter (auto-renewal, arbitration, data sale), and an LLM can now summarise any site, not only ones volunteers have reviewed.

## Attack, weakest first

- **Demand.** Not reading terms doesn't mean wanting a summary. In [one study](https://papers.ssrn.com/abstract=2757465), 74% skipped the privacy policy of a made-up social network, and most accepted. My inference is that people want to get past the box, and a warning rarely changes that if they already want the service.
- **Others have built it, and I saw little uptake.**

| Product | Users shown on the store |
|---|---|
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | 7 |
| [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) (paid access) | 15 |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | about 50 |
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (free, volunteer-rated) | about 30,000 |

  [Clear Terms](https://chromewebstore.google.com/detail/clear-terms-ai-analyzer-f/lbcemndhgjkmmijmbmomdkpipaelfaak) also sells this. ToS;DR, the best known of these, [says money is its biggest danger](https://tosdr.org/classification). [Polisis](https://alternativeto.net/software/polisis/about), an earlier attempt, is listed as discontinued by a third-party directory.
- **Base rates.** This is not a full survey. For payment, one developer's [anecdote](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) across five extensions was 0.8% free-to-paid.
- **Moat.** I see none. [Gemini in Chrome](https://www.androidpolice.com/gemini-summarize-page-chrome/) and Copilot in Edge already summarise pages, though availability varies. Each unit of your effort improves something a prompt largely does.
- **Trust.** A missed clause is worse than no summary if the user relied on it.
- **What you own.** A working build and what you learned, as far as I know. An audience or access to a paying group would matter far more than the code.
- **Time.** At a guessed 5 hours a week, another year is about 250 hours not spent on your main work. The months already spent are gone either way and shouldn't count.

## Envelope

| Input | Value |
|---|---|
| Users after a year | 1,000 (**guess**, generous next to the small listings above) |
| Paying | 1%, so 10 people (anecdote-based) |
| Price | US$3 a month (**guess**) |
| Revenue | **US$30 a month** |
| LLM cost | 1,000 users × 3 summaries × US$0.02 = **US$60 a month** (all **guesses**) |
| Time to first result | 1 week, using the current build |

Caching popular sites would cut the cost a lot, but wouldn't make US$30 worth your time. Even 30,000 users at the same rate and price is only about US$10,800 a year.

## Pre-mortem: dead in a year because

1. People installed it, forgot it and never reached for it when the "I agree" box appeared.
2. Nobody paid, because free assistants were good enough.
3. You couldn't get installs, having no channel to reach people.

## Cheapest killing test

From Monday 30 November, ask 10 people who aren't friends or family to pay US$10 up front for a year of it. Show them the current build on a site they actually use. Don't add any features first.

- **Pass:** at least 3 pay, with real money rather than "I'd use that".
- **Fail:** 2 or fewer pay, or you can't find 10 people to ask. The second also tells you that you lack a channel.
- **Drop date: Monday 7 December 2026.**

A pass wouldn't prove a business. It would only justify a second, larger test. If it fails, you could still publish it free as a portfolio piece, with a firm cap on upkeep and running costs.

## Questions that could change the verdict

1. Do you have direct access to a group that signs terms with money at stake, such as freelancers or small firms buying software? That is a different and possibly better idea, and it needs its own test.
2. Do you have real usage data? People returning to it unprompted would move me more than any argument.
3. Does yours do something a pasted prompt can't, such as alerting people when terms they've accepted change? Would anyone pay for that?
4. Was money ever the goal? If it's for learning, your portfolio or public good, "kill" is the wrong test, and the question becomes how many hours it's worth to you.
