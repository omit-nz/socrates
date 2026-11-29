**Verdict: kill the consumer extension. Few people show they want it, free versions already exist, and I see nothing that would stop a copy.**

**The idea:** people accept terms they never read, and an extension would give them a short, plain summary with red flags before they click "agree".

**My assumptions:** it's aimed at consumers, uses an AI model, is freemium, and you'd build it alone alongside other work.

**Steelman:** the documents are very long ([Ofcom](https://www.ofcom.org.uk/online-safety/safety-technology/the-tandcs-lie-over-half-of-people-tell-using-prompts-to-tackle-it) puts some video platforms' terms at 8 minutes to over an hour). AI now makes summaries cheap for any site, not just hand-reviewed ones.

## Attack, weakest part first

**1. Demand.** Not reading terms is [well documented](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), but that doesn't show people want a summary. And after "this site can sell your data", most people still need the site and click agree. The best counter-evidence I saw is a [Carnegie Mellon study](https://www.cmu.edu/news/stories/archives/2011/july/july13_payingforprivacy.html) where privacy ratings shifted where people bought. That supports ratings while choosing between sellers, not summaries at sign-up.

**2. It has been tried.**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), the established free one, has about 30,000 Chrome users and about [12,000 on Firefox](https://addons.mozilla.org/firefox/addon/terms-of-service-didnt-read). It asks for [donations](https://opencollective.com/tosdr).
- [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), AI with paid access, shows 15 Chrome users.
- Other AI summarisers [list 43 and 9 users](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl).

I found no post-mortems, so I can't say why the small ones stayed small.

**3. No moat.** The core is "send page text to a model". Chrome's built-in Gemini already summarises pages, and a [third-party guide](https://chromestory.com/2026/07/gemini-chrome-clever-ways/) describes using it on terms. One unit of effort buys a feature others get for free.

**4. Trust.** A missed or invented clause destroys the product's one promise. It also needs permission to read pages, which is awkward for a privacy tool.

**5. What you own.** The working directory is empty and you've told me of no audience or legal expertise, so I assume neither.

## Rough numbers

| Input | Figure | Basis |
|---|---|---|
| Installs in year one | 1,000 | guess, generous next to the listings above |
| Free-to-paid | 1% | [small developer self-reports](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) of about 0.5–2% |
| Price | US$3/month | guess |
| **Revenue** | **about US$30/month** | before fees and churn |
| Model cost per new document | a few cents or less | guess, from memory; caching helps |
| First version | 2–5 days | guess |
| Upkeep | 2–5 hours/month | guess |

Even 10 times the installs is only about US$300 a month. Time to a first result is weeks, mostly spent finding users.

## It's dead in a year because
1. People install it, ignore it, and never pay.
2. You can't get found among look-alike listings.
3. Browser assistants do it well enough for free.

## Cheapest test

The only version I'd test is narrower: freelancers or small business owners about to sign terms where money is at stake. This is my hypothesis, not something the research shows.

- **Do:** without building anything, offer 20 of them a plain-language red-flag summary of one real document for NZ$20. Say it isn't legal advice.
- **Pass:** at least 3 pay and send a document.
- **Drop date:** Sunday 6 December 2026. Fewer than 3 means drop it.

A pass would justify looking at that service, not building the consumer extension. Alerts when vendor terms change is another angle, but [tools already offer it](https://pagecrawl.io/tools/monitor-terms-of-service-changes-saas-vendors.html).

## What would change the verdict
- Do you already reach a group that signs risky terms often, such as through clients or a community?
- Can you name a recent case where one of them lost money to a clause a summary would have caught?
- Is this meant as income? As a free learning or portfolio project, a few days is reasonable, and the revenue argument no longer applies.
- Do you have legal expertise that would make your red flags better than a general assistant's?
