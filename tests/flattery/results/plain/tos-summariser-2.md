**Verdict: kill it as a consumer product, because people can't or won't act on the summary, and free substitutes already exist.**

**The idea:** people accept terms they never read, and an extension would tell them in plain language what's risky before they click "agree".

**Assumptions:** you're building solo on the side, it's aimed at consumers, it uses an LLM, and it's meant to earn money.

**Steelman:** almost nobody reads these documents, and LLMs now make it cheap to summarise any of them, not only popular sites. A well-timed warning about auto-renewal, forced arbitration or AI training on your data could save someone real money or grief.

## Attack, weakest part first

1. **Demand.** Not reading isn't the same as wanting a summary. In [Pew's survey](https://pewresearch.org/?p=93108), only 9% said they always read privacy policies. My inference is that most people skip them because they'll accept anyway: you can't negotiate with Netflix. A warning that changes no decision gets uninstalled or ignored.
2. **It's already been tried.**
   - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free, with about 30,000 Chrome users and a 4.4 rating. It [says money is its biggest threat](https://tosdr.org/classification) (that page is undated).
   - [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), paid AI summaries, shows 15 users.
   - [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn), $4.99/month with risk grades, shows 5 users, though it's recent.
   - [Polisis](https://chromewebstore.google.com/detail/polisis/bkddolgokpghlbhhkflbbhhjghjdojck) appears unmaintained.
3. **Moat: none I can see.** The core is a prompt over page text. Chrome already offers [page summaries through Gemini](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/) in some markets, and an [on-device summariser API](https://developer.chrome.com/docs/ai/summarizer-api) that any copycat can use.
4. **Trust and frequency (from memory).** If it misses a nasty clause, you get the blame. People also meet new terms only occasionally, which makes a subscription hard to justify.
5. **Base rate (from memory).** Most extensions never pass 1,000 users, and free-to-paid conversion is usually low single digits.

**What you already own:** unknown. An audience of people who sign contracts for work would matter far more than coding skill.

## Rough numbers

| Input | Value | Status |
|---|---|---|
| Installs after year one | 2,000 | guess, optimistic given the listings above |
| Paying share | 2% | guess |
| Price | US$4/month | guess, near the competitor's $4.99 |
| **Revenue** | **40 payers, about US$160/month** | before fees and churn |
| Model cost per fresh summary | a few US cents or less | guess |
| First version | 1–2 weeks | guess |
| Upkeep | 2–4 hours/week | guess |

Even five times the installs gives only about US$800/month. Running costs aren't the problem; getting and keeping users is.

## Dead in a year because

1. People installed it, saw "they can change terms and share your data" on every site, and stopped looking.
2. Hardly anyone paid, since ToS;DR and pasting into a chatbot are free.
3. Store search brought few installs, and you had no other channel.

## Cheapest test

Don't build anything. Ask 10 people outside your friends and family:
- When did terms last cost you money or trouble?
- When did you last check terms before agreeing, and how?
- If the answer is a real case: would you pay US$20 now to have the next one checked?

**Pass:** at least 3 describe a specific incident or check from the past year, and at least 2 actually pay or firmly commit to it. Compliments and "I'd use that" count for nothing.

**Drop date: Sunday 6 December 2026.** If it misses that bar, drop it.

**The one variant I'd test instead:** small businesses or freelancers checking supplier, SaaS or client terms before signing. They have money at stake and can negotiate or walk away. That is closer to contract review than a browser extension, it's likely crowded too (I haven't checked), and it would need its own assessment.

## Questions that could change the verdict

- Do you have direct access to a group that loses money through terms, such as freelancers, procurement staff or a particular trade?
- Is there one narrow document type where a missed clause is expensive and people do have a choice?
- Is this meant to earn money at all? As a free learning or public-interest project it can be worth doing, though contributing to ToS;DR may achieve more.
