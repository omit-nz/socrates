**Verdict: kill. A general terms-of-service summariser enters a crowded field with free substitutes and no named person who needs it, and the working prototype with 12 triers doesn't change that, because trying it is not wanting it.**

**The idea:** people who agree to terms without reading them get a short summary in the browser, so they can spot bad clauses before accepting.

**My assumptions:** it is for ordinary consumers, uses a language model, is meant to earn money, and is built by one person. The brief says nothing about whether the 12 came back, who they were or what they did with a summary.

**Steelman:** almost nobody reads these documents, and some contain auto-renewals, arbitration clauses or broad data rights. A model can now summarise any site's terms at the moment of signing, including sites no volunteer has reviewed.

## Attack, weakest part first

**1. Demand.** Not reading terms is not the same as wanting a summary. In [an experiment with 543 students on a fictitious service](https://www.yorku.ca/yfile/?p=325935), most skipped the privacy policy altogether ([study](https://papers.ssrn.com/abstract=2757465)). My inference is that people want to get past the screen. A summary adds a step, and often there is no action to take beyond accepting anyway.

**2. Who has tried.**
- [ToS;DR](https://tosdr.org/about?page=about), running since 2012, has a free extension with [about 30,000 users and a 4.4 rating](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg). It has not died, but it says money is its biggest danger.
- [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) offers risk grades and red flags at $4.99 a month. Its listing showed 5 users.
- [Terms & Privacy Smart Summary](https://chromewebstore.google.com/detail/terms-privacy-smart-summa/jadmkpnlcpcodgajeejcffajnfbfdiph) does much the same and had no ratings.
- Search turned up several more, on Chrome and Firefox.

**3. Substitutes and moat.** [Gemini in Chrome can summarise the current page](https://support.google.com/chrome/answer/16283624?hl=EN), though it isn't available to everyone yet. Pasting terms into any chatbot also works. I see no moat: a competitor can copy the prompt and the interface quickly. More effort on summaries buys little that a general assistant won't give away.

**4. Base rate.** From memory, most browser extensions never get past a few hundred users, and only a low single-digit share of free users pay. I have no measured figure for this category.

**5. What you own.** Only the prototype is described. No audience, legal expertise or distribution channel is.

**6. Time.** Your main work is not described. Store upkeep, model costs, broken page parsing and user support would all come out of it.

## Rough numbers (per 1,000 monthly users)

| Input | Value | Status |
|---|---|---|
| Share who pay | 2% | guess |
| Price per month | $4.99 | one competitor's price |
| Model cost per summary | $0.02 | guess |
| Summaries per month, free / paid user | 3 / 10 | guess |
| Payment fees | about $6 | guess |

Revenue is about $100. Model costs are about $63 and fees $6, leaving about **$31 a month**. Making $1,000 a month would take about 32,000 users, more than ToS;DR's extension shows. Caching summaries of popular sites would cut the cost, but even at zero model cost you would need about 11,000.

Build cost is low since a prototype exists. First usage evidence is a week away; I'd guess meaningful revenue is many months away, if it comes.

## It is dead in a year because

1. People install it, use it once or twice and forget it, since signing up for something new is occasional.
2. Nobody pays, because free tools are good enough.
3. A summary misses or invents a clause, trust goes, and you carry the complaint.

## Cheapest test

This is for whether anything here deserves a narrower second attempt. Ask the 12 this week:
- Have you used it since the first try, without being reminded?
- Did it ever change what you did?
- Will you pay $5 now to keep it?

**Pass:** at least 4 used it again unprompted, at least 2 can name a decision it changed, and at least 2 actually pay. These thresholds are my judgement. Friends' praise doesn't count.

**Drop date: Sunday 6 December 2026.** If it fails, stop. If it passes, look at who passed and what decision they made. That could support a narrower idea, such as warning about cancellation and renewal traps before payment, or checking supplier terms for small businesses. I haven't researched or judged either.

## Open questions that could change the verdict

- How many of the 12 came back on their own, and were any of them strangers?
- Is there a group that loses real money from missed terms and already spends time or money checking them?
- Do you have a way to reach that group?
- Does the prototype do something a chatbot can't, such as alerting you when terms you accepted change? If so, check what already does that before counting it as an edge.

Repeat use and payment from people with a specific costly problem would move me. A better summary alone would not.

**Limits of the research:** user counts and features come from store listings as fetched or searched today. One competitor page (T&C Reader) failed to load.

---

Left out of the brief:
- "I've been working on it for months."
