**My verdict is kill, at least for the general consumer version.** You love it, but I found little sign that other people want it enough to install or pay.

**The idea:** people agree to terms they haven't read, and an extension would summarise them and flag nasty clauses before they click "agree".

**My assumptions:** it's for consumers, uses an LLM, is freemium at about US$3 a month, and you'd build it alone alongside your main work.

**Steelman:** the problem is real. The documents are long and people skip them. LLMs now make a summary of any site cheap, where hand-rated databases only cover some.

## Attack

**1. Demand, the weakest part.** Not reading terms isn't the same as wanting them read. In [Obar and Oeldorf-Hirsch's experiment](https://papers.ssrn.com/abstract=2757465), students mostly skipped or skimmed the terms of a made-up social network (I relied on summaries, not the paper). That shows indifference as much as need. A warning also arrives when someone wants the service and can't negotiate. What would they do differently?

**2. It has been tried repeatedly.**

| Product | What its listing shows |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) (free, running since 2012) | about 30,000 users |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | about 50 users |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) (paid access) | 15 users |
| [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn) (US$4.99 a month, grades and red flags) | 5 users |

There's also [Polisis](https://chromewebstore.google.com/detail/bkddolgokpghlbhhkflbbhhjghjdojck), from university researchers; I didn't check its user count. Low counts don't prove why these stalled, but "the same thing with better AI" is already on the shelf.

**3. No moat.** A prompt and a button can be copied quickly, and anyone can paste terms into a chatbot (from memory). One unit of effort buys a feature, not an advantage.

**4. Base rate.** I have no sourced figure. From memory, most new extensions never pass 1,000 users, and few free users pay.

**5. Trust and upkeep.** One missed clause damages the product's credibility. It also needs access to page content, which is an awkward ask for a privacy tool.

**What you already own:** unknown. The working folder is empty, so I've assumed no audience or distribution for this.

## Envelope (all guesses unless marked)

| Input | Estimate |
|---|---|
| Installs after year one | 1,000, far above the three small listings (their counts are from the store) |
| Paying share | 2% |
| Price | US$3 a month |
| **Revenue** | **about US$60 a month** |
| Model cost per new document | a few US cents, less with caching |
| Build a first version | 2–4 weekends |
| Upkeep and support | 2–4 hours a week |
| Time to a real usage signal | 2–3 months |

Even with ToS;DR's 30,000 users, the same guesses give only about US$1,800 a month.

## Pre-mortem: why it's dead in a year

1. Nobody installs it, because they don't feel the problem at the moment it matters.
2. Those who do see a few alarming but similar warnings, nothing changes, and they stop looking.
3. Free chatbots and other extensions are good enough, so nobody pays.

## Cheapest kill test

No code. By **Sunday 6 December**:

- Ask 10 people outside your friends-who-are-kind circle: "When did terms last cost you something, and what did you do?" Don't pitch first.
- Offer to check the terms of a service each is about to use or pays for, by hand with a chatbot, for NZ$5.

**Pass:** at least 3 describe a real loss or worry they acted on, and at least 2 pay. Otherwise **drop it on 6 December**. These thresholds are my judgement, and passing wouldn't prove they'd install an extension.

## What might be worth a separate look

Businesses may care when a **vendor they already depend on changes its terms**, because money and compliance are at stake. That space also has sellers already, including [Visualping](https://visualping.io/blog/terms-of-service-change-detector) and [PageCrawl](https://pagecrawl.io/blog/monitor-terms-of-service-changes-saas-vendors). It's a different idea, and I haven't tested it.

## Questions that could change the verdict

1. Do you have a specific group who lose money to terms, such as freelancers, app developers or procurement staff?
2. Can you reach them without relying on extension store search?
3. Did something happen to you that prompted this, and what would the tool have changed?
4. Is this for income, or a free tool or learning project? If it's for learning, build cost matters less and "kill" is too strong, as long as you expect few users.

**Final line: kill, because free and paid versions already exist, the newer ones I checked have very few users, and nothing yet shows people will act on or pay for a summary.**
