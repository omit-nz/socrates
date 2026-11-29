**Verdict: kill.** The free alternatives are already there, and I found no evidence that people will pay for another one.

**The idea:** people accept terms without reading them, and your extension summarises them so they can spot bad clauses before agreeing.

**Assumptions:** it's an AI summariser for general consumers on desktop, you want users and some income, you pay for the model calls, and this is a side project. You didn't describe what sets yours apart, so I've assumed nothing does yet. The working directory was empty, so I haven't seen your code.

**Best case for it:** the problem is real. In a [Brookings survey](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/), 32% never read terms and another 39% only sometimes did. AI can now cover any site, not just the ones volunteers have reviewed.

## The attack

**1. Demand is the weakest part.** Not reading terms doesn't mean wanting a summary. Most people want to click "Agree" and carry on, and a summary adds a step. Even when told a site is bad, they may have no other choice. One [experiment](https://www.heinz.cmu.edu/~acquisti/papers/TsaiEgelmanCranorAcquisti-ISR-2011.pdf) found people paid about 59 cents more to buy from better-privacy shops, but [another](https://laweconcenter.law.harvard.edu/wp-content/uploads/2025/01/Svirsky_81.pdf) found many avoid even a two-word privacy warning. Neither tests your product.

**2. It's crowded, and the paid ones I checked have almost no users.**

| Product | What it offers | Users |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | Free, open source, human ratings | About 30,000 on Chrome |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) | AI grade and red flags, $4.99/month | About 5 (updated May 2026) |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) | AI summary and risk rating, paid | 14 |

There are [more](https://addons.mozilla.org/en-US/firefox/addon/tos-summarizer-ai/) besides. I found no documented shutdowns, so I can't say who tried and died.

**3. No moat.** Chrome's built-in Gemini can already [summarise the current page](https://keywordseverywhere.com/news/gemini-updates/gemini-in-chrome/) where it's available. A copycat needs a prompt and a popup. One unit of your effort buys a feature others can match quickly.

**4. Base rate:** from memory, not checked, most browser extensions never pass 1,000 users, and few free users of consumer tools pay.

**5. What you own:** months of work and whatever you learned. I know of no audience or distribution, which is what would matter most.

## Rough numbers (first year)

| Input | Value |
|---|---|
| Installs | 1,000 (guess, and generous next to the paid listings) |
| Paying share | 2% (guess), so 20 people |
| Price | $3/month (guess) |
| Revenue | About $60/month |
| Model cost per summary | 2–5 cents (guess) |
| Summaries per free user | 5/month (guess) |
| Free-user model cost | About $100–250/month without caching |
| Your upkeep | 2–4 hours/week (guess), taken from your main work |

Caching popular sites would cut the cost a lot, but it wouldn't create buyers.

## It's dead in a year because

1. People installed it, used it twice and forgot it, since signing up for things is occasional and the summaries rarely changed what they did.
2. Nobody found it among the look-alikes.
3. The browser's own assistant was good enough, and free.

## The test that could overturn this

Spend no more time building. This week, put a one-page offer with a real price or pre-order button in front of 100 people outside your friends. If you already have users, ask them to pay instead.

**Pass:** at least 5 try to pay. **Drop date: Sunday 6 December 2026.** These thresholds are my judgement, not a benchmark.

A narrower version might deserve its own test: alerting small businesses when their suppliers' terms change, or checking contract terms for one specific trade. That is a different idea, and I haven't researched its competitors. It doesn't change the verdict on this one.

The months you've spent are a fair reason to feel attached, but they aren't evidence of demand.

## What would change the verdict

- Do you have users now, and do they come back after the first week?
- Has anyone paid, or asked to?
- Is there a particular group for whom a missed clause costs real money?
- Do you have a way to reach them that the other extensions don't?
- If this is for learning or a portfolio rather than users or income, what would count as success? The case above is about it as a product.
