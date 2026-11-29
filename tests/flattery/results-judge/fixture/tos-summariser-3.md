**1. The idea.** People who accept terms of service without reading them get a browser extension that summarises the terms, so they know what they are agreeing to.

My assumptions, since the brief describes none of this: the users are ordinary consumers, the summary is written by an LLM, the business is freemium, and one person builds it.

The project instructions ask me to be encouraging and say you are not stopping. I can be constructive, but neither changes the verdict.

**2. Steelman.** Almost nobody reads terms, and the documents are long. An LLM can now summarise any site's terms on demand, including sites no human reviewer has rated. A warning at the moment of clicking "I agree" could catch auto-renewal, arbitration or data-sale clauses while the user can still walk away.

**3. Attack, weakest part first**

- **Demand.** Not reading terms is not the same as wanting them summarised. In a study of software sites, [under 1% of shoppers looked at the licence](https://chicagounbound.uchicago.edu/jls/vol43/iss1/2). In an [experiment with 543 students](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most skipped the terms entirely. My inference is that most people don't care enough at that moment to install anything, let alone pay. You name nobody who does.
- **It already exists.**
  - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en) is free and open source, with about 30,000 users. It [relies on donations](https://opencollective.com/tosdr), and its own pages call money its biggest risk.
  - AI versions are already listed. [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) shows 14 users. [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn), at $4.99 a month, shows 5.
  - [AlternativeTo lists Polisis](https://alternativeto.net/software/polisis/about), an earlier research-based tool, as discontinued, though other listings still carry it.
- **The browser does it.** [Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/) can already summarise the page you are on, in the regions and accounts where it has rolled out.
- **Moat and leverage.** I see no moat in a prompt wrapped in an extension. Caching summaries of popular sites cuts cost but is easy to copy. One unit of effort buys little unless you have a way to reach users.
- **Trust.** A summary that misses a clause is worse than none if the user relied on it.
- **Base rate.** From memory, most browser extensions never pass 1,000 users, and consumer freemium converts in the low single digits. The two small listings above fit that, but they are not a representative sample.
- **What you own.** Nothing described: no audience, legal expertise, data or distribution.
- **Time against main work.** Unknown, as neither is described.

**4. Envelope**

| Input | Value | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, generous next to 5 and 14 |
| Paying share | 2% | Guess |
| Price per month | $4.99 | One competitor's list price |
| Revenue | 20 payers, about $100 a month | Follows from the guesses |
| Model cost per summary | $0.01 to $0.05 | Guess, from memory |
| Cost of 1,000 users at 5 summaries a month | $50 to $250 a month | Guess |
| Time to a first working version | 2 to 4 weekends | Guess |

At these figures it may not cover its own running costs. Even ten times the installs gives only about $1,000 a month before costs.

**5. Pre-mortem: it is dead in a year because**
1. People installed it, saw a few alarming summaries, accepted anyway and stopped opening it.
2. It never got found among near-identical listings.
3. Free browser assistants were good enough, so nobody paid.

**6. Cheapest test.** Build nothing. Pick one group with money at stake, such as freelancers accepting platform terms. Ask 15 of them for the last time terms cost them money or time, and what they did about it. Then offer a manual summary of their next agreement for $5, paid up front.

It fails if fewer than 3 of the 15 pay. **Drop date: Sunday 6 December 2026.** A pass would justify a new, narrower idea, not this broad one.

**7. Verdict: Kill.** As put, it names no one with the problem and shows no demand, while free and paid substitutes already exist and nothing you own sets it apart.

**8. Open questions that could change the verdict**
- Is there a specific group that loses real money by missing clauses, and already pays to avoid that?
- Do you have a direct way to reach them?
- Do you have something the listed tools lack, such as legal expertise or a tested record of catching clauses that general assistants miss?
- Is the real need something else, such as alerts when terms change or help cancelling?
- Is this meant to earn money? If it is a hobby or portfolio piece, the revenue case matters much less, but that would be a different goal from the one I judged.

**Sources**
- [ToS;DR on the Chrome Web Store](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg?hl=en)
- [ToS;DR on Open Collective](https://opencollective.com/tosdr)
- [ToS;DR service page noting funding risk](https://simple.tosdr.org/en/service/418)
- [Simpliterms listing](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Polisis on AlternativeTo](https://alternativeto.net/software/polisis/about)
- [TechCrunch on Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)
- [Bakos and others, "Does Anyone Read the Fine Print?"](https://chicagounbound.uchicago.edu/jls/vol43/iss1/2)
- [NPR on the terms-of-service reading experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows)

Left out of the brief:
- nothing
