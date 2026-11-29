**The idea:** people who accept terms of service without reading them get a browser extension that summarises the terms, so they know what they are agreeing to.

**My assumptions:** the buyer is an ordinary consumer, you want it to earn money, summaries are AI-generated, and the 40 people are the kind you would sell to.

**Verdict: kill. You have no evidence anyone will pay (0 of 40), free alternatives exist, and nothing described sets yours apart.**

## Steelman
Almost everyone agrees to terms, and few read them. In a [Pew survey](https://pewresearch.org/?p=93108), only 9% of US adults said they always read a privacy policy before agreeing, and 36% said they never do. A one-click warning about a bad clause costs the user almost nothing.

## Attack, weakest part first
- **Demand:** not reading terms does not show that people want them summarised. It may show they don't care, or would accept anyway because they want the service. Your 40 answers point the same way on payment.
- **What the 40 don't prove:** if they are representative, 0 of 40 puts the likely ceiling on willing payers at about 7% (95% confidence). It does not rule out 1–2%. I also don't know who they were or what you asked.
- **Already tried:**
  - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), running since 2012, is free and shows about 30,000 Chrome users. It lives on donations: [Open Collective](https://opencollective.com/tosdr) shows about $17,000 raised in total and an estimated $2,800 a year. It has survived, but this is not much of a business.
  - [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), an AI summariser with paid access, shows 14 users.
  - Search also turned up [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl), [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn), [Terms Simplified](https://addons.mozilla.org/firefox/addon/terms-simplified) and [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/).
- **Base rate:** from memory, most browser extensions never pass a few thousand users, and free-to-paid conversion of a few percent is considered normal. I have no figure specific to this category.
- **Moat:** none described. From memory, general chatbots and browser assistants will summarise a pasted or open page. Each new user takes distribution effort, and a competitor can copy the core feature quickly.
- **What you own:** nothing described that makes this cheaper or better.
- **Time against your main work:** no main work was described. A first version is small, but store upkeep, support and wrong-summary complaints continue.

## Rough numbers
Every input here is a guess.

| Input | Modest case | Generous case |
|---|---|---|
| Installs after a year | 500 | 30,000 (about ToS;DR's Chrome count) |
| Share paying | 1% | 2% |
| Price per month | $3 | $3 |
| Revenue per month | $15 | $1,800 |

- **Running cost:** perhaps $0.001–0.05 per summary, depending on the model and document length. Free users cost money too.
- **Time to first result:** perhaps 2–4 weeks to a store listing, and months to learn whether anyone stays.
- **Reading of it:** the generous case needs you to match a long-standing free project's audience and then charge it.

## Pre-mortem: why it is dead in a year
1. People install it, if at all, and rarely open it, because a summary doesn't change whether they click "accept".
2. Nobody pays, since free tools do the job well enough.
3. Nobody finds it among the other summarisers.

## Cheapest test
This tests a narrower version: people who sign terms where a missed clause costs them money, such as freelancers or small-business owners accepting supplier or platform terms. It would not revive the consumer extension.

- **Do:** find 10 such people, offer to summarise and flag the next set of terms they face, by hand, and ask for $10 up front.
- **Pass:** at least 3 pay. This threshold is my judgement.
- **Drop date:** Sunday 6 December 2026. With fewer than 3 payments by then, drop the narrower version too.

## What would change the verdict
- Were the 40 the wrong people? If a specific group already pays for, or spends real time on, checking terms, that is a different idea worth judging.
- What exactly did you ask them? "Would you pay for a summariser?" is weaker evidence than a refused offer at a stated price.
- Did any of them describe a loss caused by a clause they missed?
- Is there a business buyer who must review terms repeatedly?
- Do you want income at all? As a free learning or portfolio project, the payment objection falls away, but that is a different goal from the one I judged.

## Sources
- [Pew Research](https://pewresearch.org/?p=93108) (figures taken from the search summary)
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR on Open Collective](https://opencollective.com/tosdr)
- [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl)
- [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Terms Simplified](https://addons.mozilla.org/firefox/addon/terms-simplified)
- [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/)

Left out of the brief:
- nothing
