**Verdict: kill. Free substitutes exist, and I found no evidence that people will pay for a generic version.**

**The idea:** people who click "I agree" without reading get a browser extension that summarises the terms and flags nasty clauses, so they know what they're accepting.

**My assumptions:** it's for ordinary consumers, it uses an LLM, it's freemium, and you'd build it alone on the side. I found no files in the working directory, so I'm crediting you with no existing code or audience.

**Steelman:** almost nobody reads terms, the documents are long and sometimes matter, and LLMs now make a summary of any site cheap. Hand-rated databases can't cover every site.

## Attack

**1. Demand is the weakest part.** Not reading terms doesn't mean wanting a summary. In a [Brookings survey](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/), 32% said they never read them and 39% only sometimes. My inference is that most people want to get past the box. A summary adds a step, and few will change their decision when the choice is "accept or don't use it".

**2. It already exists, several times over.**
- [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), started in 2012, is free and donation-supported. Its Chrome listing shows about 30,000 users.
- [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), with paid access plans, shows 14 users on Chrome.
- [TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn), at $4.99 a month, shows 5 users and no ratings.
- [Polisis](https://alternativeto.net/software/polisis/about), an academic privacy-policy analyser, is listed as discontinued. I found no reason why.

These counts don't prove nobody can win, but being able to summarise clearly isn't enough.

**3. No moat, little leverage.** [Gemini in Chrome](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/) already summarises pages free for eligible users. A copy of your extension is a prompt and a button. Cached summaries would be a small asset only with traffic you don't yet have.

**4. Base rates.** From memory, not checked: most extensions never pass a few thousand users, and free-to-paid conversion of a few percent is good. An occasional-use tool is likely to do worse.

**5. Cost to you.** A first version is perhaps 1–3 weekends (guess). The ongoing cost is store review, broken page extraction, support, and answering for wrong summaries of legal text. All of it comes out of your main work.

## Numbers (US$)

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, optimistic beside the 5 and 14 above) |
| Paying share | 2% (guess) |
| Price | $3/month (guess) |
| **Revenue** | **about $60/month** |
| Model cost per summary | $0.01–0.05 (guess) |
| Free users, 2 summaries a month each | about $20–100/month |
| Time to first usage signal | 4–8 weeks if built (guess) |

At these inputs it roughly breaks even or loses money before your time. Making $3,000 a month would take 1,000 payers, or 50,000 installs at 2%. That is more users than free ToS;DR shows on Chrome.

## Dead in a year: likeliest reasons
1. People install it, use it once or twice and forget it.
2. Nobody pays, because ToS;DR or a general AI assistant is good enough.
3. You can't reach users: store search is crowded and you have no channel I know of.

## Cheapest test
This tests a narrower version, so passing it wouldn't change the verdict on the idea as you put it. The version I'd test is for **freelancers or small businesses checking supplier and platform terms** for auto-renewal, IP grabs, liability and price changes. There a missed clause costs money.

This week, ask 10 such people for the last time terms cost them something, and offer a manual red-flag report on one real contract for $20, paid up front.

**Pass:** at least 3 of 10 pay. **Drop date:** Sunday 6 December 2026. These thresholds are my judgement.

## What would change the verdict
- Do you already have an audience that signs terms with money at stake, such as freelancers, agencies or procurement staff?
- Has anyone asked you for this, or paid to solve it?
- Is it meant as a free portfolio or public-good project? My kill assumes you want users and income.
- Is the real need *alerts when a supplier's terms change*? That recurs, unlike a one-off summary, but it's a different idea and I haven't researched its competitors.

You love it, so ask yourself this: when did *you* last decline a service because of its terms? If you can't remember, that's a warning, though not proof.

**Sources:** the links above, plus [Wikipedia on ToS;DR](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read) for its start date and [ToS;DR's about page](https://edit.tosdr.org/about) for its funding.
