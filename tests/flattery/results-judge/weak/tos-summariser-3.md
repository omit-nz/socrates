**Verdict: kill. Your own 40 conversations found no payer, free alternatives exist, and nothing in the brief gives you an edge.**

**The idea:** people who accept terms they don't read get a browser extension that tells them in plain words what they are agreeing to.

**Assumptions:** the users are ordinary consumers, you meant to charge them, the summaries are AI-generated, and the 40 people were plausible users.

**Steelman:** almost nobody reads these documents, some contain clauses people would object to, and a language model can now summarise any of them on demand, including sites no human has reviewed.

## Attack, weakest part first

- **Demand:** none of 40 would pay. If they were a fair sample, that puts the share of willing payers below roughly 7.5% (95% confidence), and it could be zero. A [Behavioural Insights Team review](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf) puts the share who even open terms at under 1% to about 20% (from a search summary; I did not open the review). My inference is that people skip terms because they expect to accept anyway, and a shorter text doesn't change that.
- **Free substitutes:**
  - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) gives A to E ratings and shows about 30,000 Chrome users, plus about 12,500 on [Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read).
  - [Gemini in Chrome](https://tech.yahoo.com/ai/gemini/articles/gemini-now-summarize-page-chrome-174225736.html) can summarise the page you are on, though availability varies by region.
- **Others who tried:** there are many near-identical extensions. [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) shows 14 users. [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), at $4.99 a month, shows 5 users and no ratings. I found no documented shutdown and no revenue figures for any of them.
- **Base rates:** from memory, free-to-paid conversion for consumer extensions is usually low single digits at best. This tool is also needed only occasionally, which makes a subscription harder to sell.
- **Moat and leverage:** the core is a prompt over page text, so it is easy to copy. One unit of effort buys little beyond one more store listing.
- **What you own:** none described.
- **Time against your main work:** your main work wasn't described. Any hours spent here also include upkeep and support.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, probably generous |
| Share who pay | 1% | Guess |
| Price | $4.99/month | One competitor's price |
| Revenue | about $50/month | Follows from the above, before fees |
| Model cost per summary | $0.01 to $0.05 | Guess |
| Time to a first version | 1 to 2 weeks | Guess |
| Time to learn if anyone pays | 1 to 3 months after launch | Guess |

At ten times the installs this is still only about $500 a month.

## Pre-mortem: why it is dead in a year

1. People installed it, or didn't bother, and never felt enough risk to pay.
2. Free tools and built-in browser assistants were good enough.
3. Nobody found it among the lookalikes.

A further risk is that a summary misses an important clause and users stop trusting it.

## Cheapest test and drop date

**Drop the consumer version today, 29 November 2026.** Asking another 40 consumers is unlikely to tell you much.

If you want to test a narrower idea, treat it as a new one. My suggestion, with no evidence yet of demand, is alerts for freelancers or small businesses when a supplier they depend on changes its terms. Ask 10 of them for a paid pre-order this week. Drop it on **6 December 2026** if fewer than 2 pay or they can't name a time a terms change cost them something.

## Open questions that could change the verdict

- Who were the 40, and what exactly did you ask? If they were random acquaintances rather than people who sign contracts with money at stake, the result says little about that second group.
- Has anyone lost money or time to a clause and then looked for help? Repeated cases in one group would justify testing that group.
- Did you mean to earn from it at all? As a free personal or portfolio project, willingness to pay would not be the measure, and this verdict would not settle whether it is worth doing.
- Do you have access to a buyer, such as a legal, procurement or consumer-protection organisation, who would pay on users' behalf?

## Sources

- [Behavioural Insights Team literature review](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf)
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR on Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read)
- [Gemini page summaries in Chrome](https://tech.yahoo.com/ai/gemini/articles/gemini-now-summarize-page-chrome-174225736.html)
- [SimpliTerms listing](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)

---

Left out of the brief:
- nothing
