**Verdict: kill. No one is named as having this problem, a free alternative already exists, general AI tools can do the summarising, and the AI clones I opened have almost no users.**

Your project notes ask for encouragement and mention months of work. I can't let either change the verdict. The brief describes nothing built, so I judged the idea alone.

**The idea:** people who accept terms without reading them get a browser extension that tells them in plain words what they are agreeing to. I am assuming they are ordinary consumers, the product is an AI summary with red flags, it is meant to earn money through freemium, and you are building it alone.

**Steelman:** terms are long and unread, and they can hide auto-renewals, arbitration clauses and rights over your data. A language model makes a summary of any site cheap, including sites no volunteer has reviewed.

**Attack, weakest part first**

- **Demand.** In a [2016 experiment with 543 students](https://papers.ssrn.com/abstract=2757465), 74% skipped the privacy policy, and average time on the terms was 51 seconds. That shows people don't read them, not that they want help. My inference is that most don't care enough at the moment of clicking "agree" to install anything.
- **Already taken.**
  - [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free and open source, with about 30,000 users and 4.4 stars from 133 ratings. The project [started in 2012](https://tosdr.org/en/about) and says it is funded by non-profits and donations.
  - AI versions are plentiful. Three I opened show [9 users](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi), [about 8](https://chromewebstore.google.com/detail/clearterms-tc-summarizer/cpclagdammannddponcidehlmkplnjke) and [about 13](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded). This is a small sample, not the whole market.
  - I found no documented shutdown of a terms summariser.
- **Substitutes.** Chrome has [Gemini page summaries built in](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/), though not for every user or region. Pasting the text into any chatbot also works.
- **Moat and leverage.** I see none. There is an [open-source version](https://github.com/heyseth/TLDR_Terms) to copy. Summaries of popular sites could be cached and reused, but that alone won't bring users.
- **Trust.** A summary that misses a bad clause is worse than none, and users can't check it without reading the original.
- **Base rates.** I found no reliable survival figure for extensions. From memory, most never pass 1,000 users.
- **What you own and time cost.** Nothing is described as owned. Your main work isn't described either, so I can't price the trade-off.

**Rough numbers**

| Input | Value | Status |
|---|---|---|
| Weekly active users after a year | 1,000 | Guess, and generous next to the listings above |
| Share who pay | 1% | Guess, informed by [one developer's 0.8% across five extensions](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) |
| Price | $3 a month | Guess |
| **Revenue** | **about $30 a month** | Before payment fees and running costs |
| Model cost per long document | $0.01 to $0.05 | Guess from memory |
| Time to build a first version | 1 to 3 weekends | Guess |

Even ten times the users gives only about $300 a month.

**Pre-mortem: it is dead in a year because**
1. Hardly anyone installed it, as it looked like all the other summarisers.
2. Those who did used it once or twice and had no reason to return or pay.
3. Free browser and chatbot summaries were good enough.

**Cheapest test**

This could only justify a narrower idea, not reverse the verdict on this one. My suggested candidate is freelancers or small business owners who have to accept vendor, platform or client terms. I have not researched that market.

- Ask 10 of them when terms last cost them money or trouble, and what they did about it.
- Offer to review one real document by hand for $10, paid up front.
- **Pass:** at least 3 describe a loss in the past year and at least 2 pay.
- **Drop date: Sunday 6 December 2026.** If it misses either bar, drop it.

**Open questions that could change the verdict**
- Is there a specific group that loses money because of terms they didn't read, and already pays to avoid it?
- Do you have a direct way to reach that group, such as an audience, a client base or a professional network?
- Is something already built that does more than summarise, for instance alerts when terms change? Does anyone use it repeatedly?
- Is this meant to earn money at all? As a free learning or public-interest project it would need a different test, and contributing to ToS;DR might do more good.

**Sources**
- [Obar and Oeldorf-Hirsch study (SSRN)](https://papers.ssrn.com/abstract=2757465)
- [ToS;DR extension listing](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg)
- [ToS;DR about page](https://tosdr.org/en/about)
- [ToS & Privacy Summarizer listing](https://chromewebstore.google.com/detail/tos-privacy-summarizer/cknkibclkdgjhmokdnddbbenjlfkbabi)
- [ClearTerms listing](https://chromewebstore.google.com/detail/clearterms-tc-summarizer/cpclagdammannddponcidehlmkplnjke)
- [Terms & Policies Summarizer listing](https://chromewebstore.google.com/detail/terms-policies-summarizer/picabpijbpbfacfjmbjiepnfippeaded)
- [TechCrunch on Gemini in Chrome](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/)
- [TLDR_Terms on GitHub](https://github.com/heyseth/TLDR_Terms)
- [Developer's extension monetisation figures (DEV)](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga)

Left out of the brief:
- nothing
