**My verdict is to kill it as a general consumer product, unless the test below passes by 6 December.** The months already spent don't count in its favour.

**The idea:** people accept terms they never read, and your extension gives them a plain summary so they can spot bad clauses before agreeing.

**Assumptions:** it uses an LLM, targets ordinary consumers, is meant to earn money, is a solo side project, and has no meaningful user base yet. I found no files in the working folder, so I haven't seen your work.

**Steelman:** the problem is real, the documents are long, and LLMs make a decent summary cheap. A warning at the moment of signup could stop a bad auto-renewal or data grab.

## Attack, weakest part first

**1. Demand.** Not reading terms isn't the same as wanting to. In [one experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most students spent under a minute on the terms and almost none noticed a clause giving away their first-born. A summary still asks them to stop and read, usually when they want to get on with signing up.

**2. It's crowded, and the new entrants I checked are tiny.**

| Product | Chrome users | Price |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | 30,000 | free, donations |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 50 | none listed |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | 15 | paid access |
| [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | $4.99/month |

The leader also has about [12,000 on Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read). [Polisis](https://arxiv.org/abs/1802.02561), a university research tool, tried automated policy analysis in 2018; I couldn't confirm whether it still runs.

**3. No moat.** [Chrome's Gemini can summarise a page](https://tech.yahoo.com/ai/gemini/articles/gemini-now-summarize-page-chrome-174225736.html) where it's available, and anyone can paste terms into a chatbot. A prompt and a popup are quick to copy. One unit of effort buys features that don't bring users.

**4. Trust.** A missed clause damages you, and "not legal advice" weakens the promise. Sending page text to your server is also awkward for a privacy-minded buyer.

**Base rates:** from memory, most extensions never pass 1,000 users. [One developer's report](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) across five extensions put free-to-paid at 0.8%, which is a single anecdote.

**What you own and what it costs:** I know of no audience or contacts that would help. You have code and some knowledge of the problem. Every further month comes out of your main work.

## Envelope numbers

| Input | Value |
|---|---|
| Price | $3/month (guess) |
| Free-to-paid | 1% (guess, near the anecdote) |
| 1,000 active users | 10 payers, $30/month |
| Target of $2,000/month (guess) | about 670 payers, or **67,000 active users** |
| Model cost per summary | $0.01–0.05 (guess) |
| Time to first demand signal | one week |

That target needs more than twice ToS;DR's Chrome user count, before fees and churn.

## It's dead in a year because
1. People install it, then forget it, because they rarely care at signup.
2. Nobody finds it among the lookalikes.
3. Free summaries from browsers and chatbots are good enough, so nobody pays.

## This week's test
Don't write more code. Offer a year for $20, refundable, to 20 people who aren't friends or family, using screenshots or what you already have.

- **Pass:** at least 3 actually pay. Compliments and "I'd use that" count as zero.
- **Drop date:** **Sunday 6 December 2026**. With fewer than 3 payments, stop.
- **Already published?** Also check weekly active users and summaries per user. Frequent repeat use by strangers would be evidence against my view.

A pass wouldn't prove you can reach 67,000 users. It would only earn a second test, on how to reach them.

**One narrower angle, untested:** small businesses or freelancers who sign vendor and platform terms, and lose money when those change. "Tell me when a term I depend on changes, and what it means for me" is a different product with a clearer reason to pay. I haven't checked its competitors, so don't treat it as a rescue yet.

**Verdict: kill the consumer summariser, because demand is weak, free substitutes exist and I see no defence against copies; only paid commitments by 6 December should reopen it.**

## Questions that could change this
1. Is it live, and how many strangers still use it after a month?
2. Do you have a direct route to a group that already worries about terms?
3. Is income the goal? As a free portfolio or public-interest project, it could be worth finishing on a fixed time budget.
4. Does it do something a chatbot can't, such as tracking changes or checking terms against a user's own rules?
