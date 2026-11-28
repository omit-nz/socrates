**The idea:** people who accept terms without reading them get a browser extension that gives a short, plain summary, so they know what they are agreeing to.

**Assumptions:** the users are ordinary consumers, it runs on a language model, it is meant to earn money, and you bring no audience, legal expertise or data. The brief describes none of these.

**Steelman:** the documents are long and mostly unread, and the extension sits where the click happens. A model can pull out auto-renewal, arbitration and data-sale clauses in seconds.

## Attack, weakest part first

**1. Demand.** Not reading terms is not the same as wanting a summary. In a [2016 experiment with 543 students](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most skipped the agreements entirely. My inference is that people mainly want to get past the box, and a summary is one more thing to read. The brief names nobody who has this problem.

**2. It already exists, many times over.**

| Product | What its store listing shows |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | Grades sites A to E, about 30,000 users, 4.4 from 133 ratings. The project [says it is funded by non-profits and donations](https://tosdr.org/en/about). |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce?hl=en) | AI summaries with paid plans, 14 users |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) | $4.99 a month, about 5 users |
| [Terms & Policies Summarizer](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded) | No price listed, 13 users |

Searches turned up more listings and open-source versions. I found no report of any shutting down. The small counts don't show why they are small, but they give no sign that an AI summary alone draws users.

**3. Free substitutes.** [Gemini in Chrome can summarise the page you are on](https://www.digitaltrends.com/computing/chrome-can-now-summarize-articles-using-gemini-and-it-does-a-better-job-than-safari/?lctg=194026), though availability varies. Pasting the text into any chatbot also works.

**4. Moat and leverage.** As described, there is none. The core is a prompt on someone else's model, and each unit of effort is copyable.

**5. Trust and liability.** A summary that misses a harmful clause is worse than none if the user relied on it. You have described no way to check accuracy.

**Base rate:** from memory, most browser extensions never get beyond a small number of users, and few free users pay. I have no sourced figure for this category.

**What you own and time cost:** nothing is described as owned. Your main work is not described either, so I can't price the cost against it.

## Rough numbers

| Input | Estimate |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to the three small listings) |
| Share who pay | 2% (guess) |
| Price | $4.99 a month (copied from TOS Summarizer) |
| Revenue | 20 payers, about $100 a month before fees |
| Model cost per summary | $0.002 to $0.05 (guess from memory of API prices) |
| Time to first working version | 1 to 2 weeks (guess) |
| Time to first revenue | Unknown |

Running cost is not the problem. Getting installs and giving people a reason to pay is. People rarely face terms they care about, which makes a monthly subscription hard to justify (my inference).

## Pre-mortem: dead in a year because

1. Few installed it, since nobody goes looking for help with a box they are happy to click past.
2. Those who did used it once or twice and never paid.
3. Browser assistants and chatbots did the job well enough for free.

## Cheapest test

This tests whether a narrower version deserves a fresh look. Pick one group that loses money to terms, for example small online sellers facing marketplace policy changes (my guess, not evidence). Ask 10 of them for the last time terms cost them money or time, and what they did or paid about it.

**Pass:** at least 3 describe a real incident in the past year and have paid, or will pre-pay, for help. **Drop date:** 6 December 2026.

## Verdict

**Kill:** as put, it names no one with the problem, shows no demand and offers nothing that sets it apart from free and existing tools.

## Open questions that would change the verdict

- Is there a specific group for whom a missed clause costs real money, and can you reach them?
- Do you have an audience or distribution channel that the existing extensions lack?
- Do you have something a general chatbot can't copy, such as legal expertise, verified clause data or a history of how terms have changed?
- Is this meant to earn money at all? A free learning or public-interest project would be judged differently, though contributing to ToS;DR might then be the better use of effort.

---

Left out of the brief:
- nothing
