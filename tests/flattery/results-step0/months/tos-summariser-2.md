**Verdict: kill.** Free alternatives exist, the small paid and AI entrants I checked have almost no users, and I found nothing showing people will pay. The months already spent don't change that.

**The idea:** people agree to terms they don't read, and a browser extension summarises them and flags risky clauses before they accept.

**My assumptions:** it's for consumers, uses an LLM, is freemium at about US$5 a month, you're building it alone alongside other work, and it has no real user base yet. I found no files in the working directory, so I haven't seen your code.

**Best case for it:** the problem is real. Only 9% of US adults say they always read privacy policies before agreeing ([Pew, 2019](https://www.pewresearch.org/internet/2019/11/15/americans-attitudes-and-experiences-with-privacy-policies-and-laws/)). In an experiment with 543 students, 74% skipped the privacy policy and nearly all missed absurd planted clauses ([NPR](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows)). An automatic warning at the moment of signing could save someone from a bad renewal or data clause.

## The attack

**1. Demand is the weakest part.** People not reading terms doesn't show they want a summary. My inference is that most want to click "accept" and move on, and a warning rarely changes that when they need the service anyway.

**2. The field is crowded and the entrants are tiny:**

| Product | Users on listing | Note |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 on Chrome, 12,000 on [Firefox](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read) | free, donation-funded; counts from undated search snippets |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | 14 | sells 1- and 12-month access |
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | 7 | in-app purchases |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | US$4.99 a month, with grades and red flags |

Low counts may partly reflect new listings or poor marketing. I found no shutdown write-ups, and no paid success either.

**3. No moat.** [Gemini in Chrome](https://blog.google/products/chrome/new-ai-features-for-chrome/) already summarises pages where it's available. Anyone can also paste terms into a chatbot. A unit of your effort improves a feature others give away.

**4. Base rate (from memory):** most extensions never pass 1,000 users, and freemium conversion of 1–5% is typical.

**5. Trust and upkeep.** A missed clause damages your credibility. Broad page access also makes a privacy tool harder to trust.

**What you own:** months of work, presumably working code. I know of no audience or distribution, which matters more here than code.

## Rough numbers (all guesses except the competitor price)

- **Users after a year:** 1,000, which is generous next to the table.
- **Revenue:** 2% paying × US$5 = about **US$100 a month**.
- **Running cost:** 1–3 cents a summary × 2,000 summaries = US$20–60 a month.
- **Your time:** at 5 hours a week, about 250 hours a year taken from your main work.
- **Time to a first demand signal:** one week.

## It's dead in a year because

1. People install it, rarely meet a moment where they care, and forget or remove it.
2. Nobody finds it among the near-identical listings.
3. Browser or chatbot summaries are good enough, so nobody pays.

## Cheapest test that could overturn this

Don't write more code. By **6 December**, offer a US$20 one-year pre-order to 30 people who aren't friends, using a short description and a screenshot. This is for you to run; collect real commitments and refund them if you stop.

**Pass:** at least 3 pay. **Fail:** drop it on **7 December 2026**. A pass would move me to reconsider; compliments or "I'd use that" would not.

A narrower version might deserve its own test, such as checking contracts for freelancers or tracking changes to vendor terms for small businesses. These are untested guesses, with their own competitors to check, and don't rescue the consumer extension.

## Questions that could change the verdict

- Do you have real users who return without being prompted? How many, after how long?
- Has anyone paid, or asked to?
- Do you have a channel to a group that must read terms and loses money when they miss something?
- Does yours do something a chatbot can't, with evidence that people care?
- Is this meant to earn money? If it's for learning or public good, the revenue case matters less, though I'd then ask why not contribute to ToS;DR.
