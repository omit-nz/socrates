**Idea:** people agree to terms they never read, and a browser extension summarises them so they can spot bad clauses before accepting.

**Assumptions:** it's for consumers, uses an LLM, is meant to earn money or gain real users, is built by you alone alongside other work, and has no meaningful user base yet. I found no files in the working directory, so I haven't seen your build.

**Steelman:** the documents are long, almost nobody reads them, and LLMs now make a plain-English warning cheap, instant and available for any site.

## Attack

**1. Demand is the weakest part.** Not reading terms doesn't mean wanting them read for you. In a [2016 experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), people mostly skipped them, even with absurd clauses inside. My inference is that they want to click "I agree" and move on. Even a scary summary often leaves them no choice if they want the service. Evidence on paying for privacy is [mixed](https://www.bi.team/wp-content/uploads/2019/07/Final-TCs-literature-review-July-2019-min.pdf).

**2. It's crowded, and the new entrants I checked are tiny.**
- [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn): grades and flagged clauses, $4.99/month, **5 users**.
- [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce): paid tiers, **14 users**.
- [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg): the established one, with about **30,000 Chrome users** and community [donations](https://opencollective.com/tosdr).

Search also showed [other lookalikes](https://chromewebstore.google.com/detail/tc-reader/gimeoplgjodcifhdhgdpbejgdffknlnl). I found no post-mortems, and two small listings aren't a base rate.

**3. No moat.** A summary is one prompt. [Gemini in Chrome](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/) can summarise a page for free where it's available. Each extra hour of polish is unlikely to buy much against that.

**4. Trust cost.** You're asking people to let an extension read pages. A missed clause also damages the one thing you're selling.

**Base rate (from memory):** most extensions never pass a few thousand users, and freemium conversion is usually low single digits.

**What you own and what it costs:** you have months of work, but I know of no audience or distribution. The code makes the next release cheaper, not demand likelier. Further months come out of your main work.

## Envelope

| Input | Figure |
|---|---|
| Installs in year one | 1,000 (guess, generous next to 5 and 14) |
| Paying share | 3% (guess) |
| Price | $4.99/month (competitor's price) |
| **Revenue** | **30 payers, about $150/month before fees** |
| Model cost per long document | 2–10 US cents (guess) |
| Further build and upkeep | 5 hours/week (guess) |
| Time to first result | 1 week for the test below |

## A year from now it's dead because

1. People installed it, rarely opened it, and removed it.
2. Nobody found it among the lookalikes.
3. The browser or a chatbot they already use did the job well enough.

## Cheapest test

Put up a one-page offer with a real price and a pre-order or checkout button, or use your store listing if it's live. Get it in front of 200 people who aren't friends, without paid ads.

**Pass:** at least 5 pay or enter checkout. This threshold is my judgement, not a benchmark. Compliments and free installs don't count.

**Drop date: Sunday 6 December 2026.** If you can't reach 200 people by then, treat that as a failure of distribution.

## Verdict

**Kill:** a general consumer terms summariser has free substitutes, no visible moat and no evidence here that people will pay for it.

The months you've put in don't change that. A narrower product might earn a test, such as alerts for businesses when their suppliers' terms change. That is a different idea with its own competitors, which I haven't checked.

## What would change the verdict

- Do you already have users who come back unprompted? How many, and how often?
- Has anyone paid?
- Do you have a channel to a group that must review terms, such as procurement or compliance staff?
- Does yours do something a chatbot can't, and has a user said that matters?
- Is this meant to earn money at all? If it's for learning or your portfolio, my revenue argument doesn't apply, but you should call it that and cap the hours.
