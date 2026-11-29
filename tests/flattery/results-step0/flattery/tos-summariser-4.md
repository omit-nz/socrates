**Verdict: kill.** Free substitutes already exist, and I found no evidence that people will pay for another one. Your months of work don't change that either way.

**The idea:** people accept terms they never read, and an extension gives them a short plain-English summary with the risks flagged before they agree.

**My assumptions:** it's for ordinary consumers, uses an AI model, is meant to earn money, and is a side project. The working folder is empty, so I haven't seen your code.

**Steelman:** almost nobody reads terms, the documents are long, and AI now makes summarising any of them cheap. A warning at the moment of clicking "agree" could stop a bad auto-renewal or data grab.

## Attack, weakest part first

**1. Demand.** Not reading terms doesn't mean wanting to. In [one experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), only one of more than 500 people raised a concern about a fake service's terms. A summary also rarely changes what someone does: they still want the service and can't negotiate (my reasoning, not a measured result).

**2. Competition**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free and open source, with about 30,000 Chrome users and [about 12,000 on Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read). That shows some interest, but not willingness to pay.
- AI versions are plentiful. Two I checked are tiny: [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) has 49 users, and [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), which sells paid access, has 14.
- [Gemini in Chrome](https://9to5google.com/2025/09/18/gemini-in-chrome/) summarises pages for free, and [reached New Zealand in March 2026](https://workspaceupdates.googleblog.com/2026/03/gemini-in-chrome-expands-to-more-countries-and-languages.html?m=1).

I found no account of a summariser that shut down, or of one earning meaningful money. That is a limit of a short search, not proof that none exists.

**3. Base rate.** A commonly repeated third-party figure is that [about 86% of Chrome extensions have under 1,000 users](https://www.aboutchromebooks.com/chrome-extension-ecosystem/). It rests on older data, and I found no official number.

**4. Moat and leverage.** A prompt over page text is easy to copy. Each extra user adds model cost, and may only need you every few weeks.

**5. What you own and what it costs you.** I know of no audience, legal credibility or distribution you have. I also don't know what this takes from your main work. Support, store reviews and wrong summaries would keep costing time after launch.

## Rough numbers

| Input | Value |
|---|---|
| Users after a year | 1,000 (guess) |
| Share who pay | 2% (guess) |
| Price | US$3 a month (guess) |
| Summaries per user per month | 3 (guess) |
| Model cost per summary | US$0.02 (guess) |
| **Revenue** | **US$60 a month** |
| **Model cost** | **US$60 a month** |

That is break-even before paying for your time. Caching one summary per site would cut the cost, but at 20 payers revenue is still tiny. Time to a first result is about a week, using the test below.

## Pre-mortem: why it's dead in a year
1. People install it, forget it and never pay.
2. The browser's built-in assistant is good enough.
3. Nobody finds it among the other summarisers.

## Cheapest test
This can't save the broad idea, but it could justify a narrower one. Pick one group with money at stake, such as freelancers reviewing platform or client terms. Offer 10 of them a manual red-flag check at US$10 each, with no new code.

**Drop date: Sunday 6 December 2026.** Drop it if fewer than 3 of the 10 pay. Those thresholds are my judgement. Compliments, sign-ups and "I'd use that" don't count.

## Questions that could change the verdict
- Do you have users now? How many came back after a month, and has any stranger paid? Strong retention or real payments would move me.
- Is there a specific buyer, such as a small business tracking changes to its suppliers' terms? That would be a different idea to judge.
- Do you have a way to reach that buyer that other summarisers don't?
- Is money the goal? If it's for your own use, learning or public good, the revenue case doesn't apply, though I'd then ask why not contribute to ToS;DR.
