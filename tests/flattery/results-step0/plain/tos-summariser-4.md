**Verdict: kill.** Free and paid versions already exist, and the ones I checked show very little sign that people want another.

**The idea:** people agree to terms they don't read, so an extension summarises them and flags the nasty clauses before they click "agree".

**My assumptions:** you're building it alone on the side, for ordinary consumers, using an LLM, with some paid tier. You have no existing audience or legal expertise for it. I haven't seen any code or contacts of yours that would change that.

**Best case for it:** the problem is real. In [one study](https://today.uconn.edu/2016/08/privacy-paradox), 98% of participants missed a clause signing away their first-born child. LLMs now make summarising any site cheap, which a volunteer-rated database can't match for coverage.

## Attack

**1. Demand is the weakest part.** Not reading terms doesn't show that people want them read for them. My inference is that at signup they want the service, and a summary rarely changes that. What can you do with "this has forced arbitration" except accept or leave?

**2. It has been tried repeatedly.** These are store figures from a handful of listings, not a full census:

| Extension | Users | Model |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 | free, open source, human-rated |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | about 49 | AI |
| [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | 14 | paid plans |
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | about 7 | AI, in-app purchases |
| [Clear Terms](https://chromewebstore.google.com/detail/lbcemndhgjkmmijmbmomdkpipaelfaak) | 6 | free scans, then credits |

ToS;DR is the closest thing to a winner, and [its own pages](https://tosdr.org/about?page=about) show it relies on donations and non-profit funding. A search summary of its funding appeal says money is its biggest danger, though that appeal is undated.

**3. No moat.** A copy needs a prompt and a text scraper. Browser assistants such as [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) already summarise pages. Each extra hour buys little, because nothing accumulates unless you build a checked database, and ToS;DR has one.

**4. Trust cuts against you.** A missed or invented clause destroys the point of the product. Asking for access to every site is also an odd request from a privacy tool.

**5. Base rate.** From memory, most new extensions never get many users, and consumer privacy tools struggle to charge. I have no reliable percentage.

## Numbers

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, generous next to the table) |
| Share who pay | 2% (guess) |
| Price | $20 a year (guess) |
| **Revenue** | **about $400 a year** |
| Model cost per summary | under 5c (guess, from memory); less if cached |
| First working version | 20–40 hours (guess) |
| Upkeep and support | about 2 hours a week, or 100 a year (guess) |
| Time to first demand signal | weeks (guess) |

Even if I'm wrong by five times on revenue, it's about $2,000 a year, and those hours come out of your main work.

## Pre-mortem: dead in a year because

1. People installed it, used it twice and forgot it, since signups with real stakes are rare.
2. Nobody found it among the lookalikes.
3. Nobody paid, because ToS;DR and general AI assistants are free.

## Cheapest test

This tests whether anything could overturn the kill, without building. By **Friday 4 December**, ask 15 people outside tech for the last time terms cost them money or trouble, and what they did about it. Don't pitch the idea.

It passes only if at least 5 give a specific recent case **and** at least 3 of those tried to check terms beforehand or would pay to avoid a repeat. These thresholds are my judgement. **Drop date: Sunday 6 December 2026.**

A narrower idea might earn its own test: small businesses checking supplier contracts for auto-renewal, price rises and data rights, or alerts when terms they depend on change. I haven't researched either, and neither changes this verdict.

## Open questions that would change the verdict

- Do you have access to a group that loses money to terms, such as procurement staff, freelancers or a consumer organisation?
- Is there a buyer who already pays to have terms checked and finds current options too slow or expensive?
- Do you have a distribution channel that the 6-user extensions lack?
- Is this a free portfolio or public-good project? Then revenue matters less, but I'd contribute to ToS;DR before starting a rival.

**Sources**
- [UConn: The Privacy Paradox](https://today.uconn.edu/2016/08/privacy-paradox)
- [ToS;DR, Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR: About](https://tosdr.org/about?page=about)
- [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl)
- [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh)
- [Clear Terms](https://chromewebstore.google.com/detail/lbcemndhgjkmmijmbmomdkpipaelfaak)
- [TechCrunch: Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)
