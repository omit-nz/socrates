**Verdict: kill. Free and paid versions already exist, and nothing in the brief shows that anyone wants another.**

Your project instructions ask me to be encouraging and mention months of work. Neither changes the verdict. I judged only the brief and did not read the rest of the repository.

**The idea:** people who accept terms without reading them get a browser extension that summarises those terms, so they know what they are agreeing to.

**Assumptions:** the buyers are ordinary consumers, the extension uses a language model, it would charge by freemium subscription, and you are building it alone.

**Steelman:** almost nobody reads these documents, and some contain terms people would object to. Language models make a plain summary cheap, and an extension can offer it at the moment of clicking "agree".

**Attack, weakest part first**

1. **Demand.** The brief names nobody who has this problem. In [an experiment with a fake social network](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), 74% of students skipped the privacy policy. That shows people don't read terms, not that they want help reading them. My inference is that most want to get past the box.
2. **Competition.**
   - [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) has about 30K Chrome users and a 4.4 rating from 133 ratings. It grades services from A to E using [volunteer curators](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn't_Read).
   - AI versions show little traction: [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) has 5 users and charges $4.99 a month for Pro, [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) has 14, and [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) about 43.
   - Chrome has [a built-in Gemini page summary](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026).
3. **Moat and leverage.** I see no moat in a prompt wrapped in an extension. Cached summaries of popular services would be reusable, but others can build the same cache. A missed or invented clause would also cost you trust.
4. **Base rates.** From memory, most browser extensions never get beyond a few hundred users, and free consumer tools convert a low single-digit percentage to paid.
5. **What you own:** none described, so no audience or distribution advantage.
6. **Time:** your main work was not described. Store upkeep, support and model bills would continue after launch.

**Rough numbers**

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, generous next to the AI listings above) |
| Share who pay | 2% (guess) |
| Price | $4.99 a month (copied from one competitor) |
| Revenue at the end of year one | 20 payers, about $100 a month |
| Model cost per new summary | 1 to 10 cents (guess) |
| Build time | 40 to 80 hours (guess) |
| Time to first real signal | 4 to 8 weeks after launch (guess) |

**Pre-mortem: why it is dead in a year**

1. Nobody installs it, because people don't go looking for help with something they are happy to ignore.
2. The few who install use it rarely and won't pay.
3. A free general assistant or ToS;DR is good enough.

**Cheapest test**

This is for a narrower idea and does not rescue the one in the brief. Pick one group with money at stake in terms, such as freelancers or small sellers on marketplaces (my suggestion, with no evidence yet). Ask 10 of them about the last time a term cost them money or worry, and what they did about it. Then offer a manual review of one agreement for $10.

**Pass:** at least 3 of the 10 pay. **Drop date:** Sunday 6 December 2026.

**Verdict: kill the terms-of-service summariser as put. No demand is shown, free substitutes exist, and the paid listings I checked give no sign of traction.**

**Open questions that could change the verdict**

- Is there a specific group that loses money because of terms it didn't read, and already pays to avoid that?
- Do you have a direct way to reach that group?
- Is there anything built, with people using it repeatedly or paying? None was described.
- Can you do something a general assistant can't, such as alerting people when terms they accepted change in a way that costs them? I did not check who already does this.

**Sources**
- [NPR on the terms-of-service experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows)
- [ToS;DR Chrome listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR on Wikipedia](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn't_Read)
- [TOS Summarizer listing](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn)
- [Simpliterms listing](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce)
- [Terms Summarizer listing](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) (user count taken from search results)
- [Digital Trends on Chrome's Gemini summary](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026)

Left out of the brief:
- nothing
