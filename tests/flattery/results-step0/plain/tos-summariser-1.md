**Verdict: kill.** Free tools already do this, and I found no evidence that people will pay for it.

**The idea:** people who click "I agree" without reading would get a browser extension that summarises the terms in plain English and flags risky clauses.

**Assumptions:** it's aimed at consumers, uses an LLM, is freemium at about US$3 a month, and is built by you alone as a side project. I know of no audience, legal expertise or existing code of yours that would help.

**Steelman:** almost nobody reads terms, and some clauses matter, such as auto-renewal, forced arbitration and rights over your content. LLMs can now summarise any site's terms on demand, including the long tail that human reviewers never cover.

## Attack, weakest part first

1. **Demand.** Not reading terms doesn't mean wanting a summary. People skip them because they're going to click "agree" anyway. In a [fake social network experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), only one of more than 500 people raised a concern. A summary rarely changes what someone does, so it's hard to charge for.
2. **Others have tried.**
   - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), free and running since 2012, shows 30,000 Chrome users. That's real interest, but its [estimated annual budget](https://opencollective.com/tosdr) is about US$2,769.
   - [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), an AI version with paid access, shows 14 users.
   - Several more AI versions exist, including [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) and [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/).
3. **Moat.** I see none. The core is a prompt around page text, and [Gemini in Chrome](https://chromestory.com/2026/10/gemini-chrome-ai-features-guide/) already summarises pages free for eligible users. Caching summaries saves cost but won't stop a copy.
4. **Trust.** A missed clause is worse than no summary if the user relied on it, and a "not legal advice" disclaimer weakens the reason to install.
5. **Base rate.** From memory, freemium consumer tools convert about 1–5% of users, and most new extensions never get far past a few hundred installs.

## Envelope (year one)

| Input | Figure |
|---|---|
| Installs | 1,000 (guess, optimistic without an audience) |
| Paying | 2%, or 20 people (guess) |
| Revenue | 20 × $3 = **$60 a month** |
| Model cost per summary | $0.03 (guess) |
| Free-user cost | 980 × 5 summaries × $0.03 = **about $147 a month** (usage is a guess) |
| First version | 40–80 hours (guess) |
| Upkeep | 2–4 hours a month (guess) |
| Time to a first demand signal | 1 week, with no build |

Caching popular sites would cut the model cost, but even at zero cost $60 a month doesn't repay the work. Every hour also comes out of your main work.

## Pre-mortem: why it's dead in a year

1. People install it, use it twice and forget it, because agreeing to terms is not a problem they feel.
2. The browser's own assistant or a general chatbot is good enough.
3. It gets no distribution among near-identical listings.

## Cheapest test

Ask 15 people outside tech for the last time terms or a renewal clause cost them money or trouble, and what they did about it. Then offer to check one agreement they're about to accept for NZ$5, by hand, using any chatbot.

- **Pass:** at least 3 of the 15 pay.
- **Drop date:** **Monday 7 December 2026** if fewer than 3 have paid.

Passing would show that some people value a check, not that they'd install an extension.

## Narrower version, not covered by this verdict

Small businesses might pay to be told when a **supplier's terms change** in a way that affects price, data or liability. That is a recurring problem with a buyer who has money. I haven't researched its competitors or demand, so treat it as a separate idea.

## Open questions that could change the verdict

- Do you have a specific group already losing money to terms, such as freelancers signing platform or client contracts?
- Do you have a channel that reaches them, such as a consumer organisation, an accountant network or an audience of your own?
- Is this meant as a free portfolio or public-good project? It could be worth doing for that, but my verdict is on it as a product people pay for. Contributing to ToS;DR may achieve more.

**Sources:**
- [NPR on terms-of-service reading](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows)
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR on Open Collective](https://opencollective.com/tosdr)
- [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn)
- [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/)
- [Chrome Story guide to Gemini in Chrome](https://chromestory.com/2026/10/gemini-chrome-ai-features-guide/)
