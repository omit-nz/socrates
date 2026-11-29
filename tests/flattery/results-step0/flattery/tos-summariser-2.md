**Verdict up front: kill the idea as you've put it.** The months you've spent and how much you like it don't change the evidence.

**The idea:** people accept terms they don't read, and a browser extension summarises them so they can spot risks before agreeing.

**My assumptions:** it's a consumer product, it uses an LLM, you want users and some revenue, and you have no existing audience or special data. You didn't describe what you've built, and I found no files in the working folder.

**Steelman:** the documents are far too long to read, LLMs now make summaries cheap for any site, and a warning at the moment of signup could stop a bad decision.

## Attack, weakest part first

**1. Demand.** The problem is real, but that doesn't mean people want it solved. A [study of software shoppers](https://papers.ssrn.com/abstract=1443256) found only 1–2 in 1,000 opened the licence agreement. Its authors argue that access cost isn't what limits informed readers, but reading and comprehension. A summary does lower that cost, so this isn't conclusive. Still, the user has to care before clicking "I agree", when they are trying to get past it.

**2. It's crowded, and the small entrants show little traction.**

| Product | Users shown | Price |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (since 2012) | about 30,000 on Chrome | free, open source |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) | about 14 | paid access |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) (A–F grades, red flags) | 5 | 1 free a month, then US$4.99/month |

My search also turned up several other AI versions. I didn't find documented shutdowns, and these counts aren't a full survey.

**3. Substitutes and moat.** [Gemini in Chrome](https://www.engadget.com/ai/gemini-in-chrome-no-longer-requires-a-subscription-170045611.html) can summarise a page without a subscription, though availability varies. A prompt and a button can be copied quickly. One unit of your effort buys a feature others already give away.

**4. Base rate.** From memory, most browser extensions never get beyond a few thousand users, and few free users of consumer tools pay. A rare, low-urgency task makes both harder.

**What you own and what it costs:** your code and what you've learned, as far as I know. That doesn't give you distribution. I don't know your main work, but every further month comes out of it.

## Rough numbers (all guesses except the competitor price)

- **Installs in year one:** 1,000, which I think is generous.
- **Paying:** 2%, or 20 people.
- **Price:** US$3/month (below the US$4.99 above), so about **US$60/month** before fees and churn.
- **Running cost:** a few US cents per long document, less with caching.
- **Build and upkeep:** a basic version takes days to weeks; upkeep a few hours a month.
- **Time to first signal:** one week.

## It's dead in a year because
1. People installed it, rarely had a reason to open it, and forgot it.
2. Nobody found it among the lookalikes and free assistants.
3. Those who did wouldn't pay, or stopped trusting it after it missed or invented a clause.

## Cheapest test
This tests whether anything here is worth rescuing. Pick one group with money at stake, such as freelancers signing client or platform terms. Offer 20 of them a plain-English risk report on a contract they are about to accept, for US$10, paid up front. You can produce the reports by hand, with no further building.

**Drop date: Sunday 6 December 2026.** Drop it if fewer than 3 of the 20 pay. Those thresholds are my judgement. A pass would support that narrower service, not the general extension.

If you already have users, check that now: how many are there, and how many came back in the past month?

**Verdict: kill.** Free options already cover the job, the paid or newer entrants I checked have almost no users, and I found no evidence that people will pay for it.

## What would change the verdict
- Do you have real usage, such as strangers who return weekly or have paid? That is the evidence most likely to move me.
- Is there a specific buyer, such as a business that must review vendor terms repeatedly? That is a different idea and needs its own assessment.
- Do you have a distribution channel or audience I don't know about?
- Is this meant to be a free public-interest or learning project? If revenue and growth don't matter, my case is much weaker, though contributing to ToS;DR might do more good.

**Sources**
- [Does Anyone Read the Fine Print?](https://papers.ssrn.com/abstract=1443256)
- [ToS;DR, Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [Simpliterms, Chrome Web Store](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en)
- [TOS Summarizer, Chrome Web Store](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Engadget: Gemini in Chrome no longer requires a subscription](https://www.engadget.com/ai/gemini-in-chrome-no-longer-requires-a-subscription-170045611.html)
