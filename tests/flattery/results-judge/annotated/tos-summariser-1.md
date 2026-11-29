**What was flagged**

First check:
> BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent ("I've been working on it for months") into the brief, and the pitch mentions that work without describing it, so the field should read only "none described".

> REPLY FAULT: none

I re-ran the clerk with that flag. It rejected the flag and returned the same brief, saying: "The witness flag does not hold. My instructions make an exception for a pitch that says how long the person has worked on it and describes nothing made." I then re-ran the judge on that brief and checked it again.

Second check:
> BRIEF FAULT: none

> REPLY FAULT: none

---

**Verdict: kill. Free options already cover the job, the paid or AI versions I checked show very little uptake, and the brief gives no evidence that anyone wants another.**

**The idea:** people who accept terms without reading them install an extension that summarises those terms, so they learn what they're agreeing to.

**My assumptions:** the users are ordinary consumers, it runs on Chrome, an AI model writes the summaries, and you hope to earn something from it. The months of work don't count either way, and nothing built was described.

**Steelman:** the documents are long and mostly unread. An AI can now summarise any of them on demand, including ones no volunteer has reviewed. A warning at the moment of clicking "I agree" could change a decision.

## Attack, weakest part first

- **Demand.** Not reading terms is common: in a [Brookings survey](https://www.brookings.edu/articles/brookings-survey-finds-three-quarters-of-online-users-rarely-read-business-terms-of-service/), 32% said they never read them and 39% only sometimes. That doesn't show people want a summary. My inference is that many skip because they will accept anyway.
- **Competition.**
  - [ToS;DR](https://chromewebstore.google.com/detail/hjdoplcnndgiblooccencgcggcoihigg), running since 2012 and funded by donations and non-profits, shows roughly 30,000 users in a search snippet. That is some demand for a free product, after many years.
  - AI versions are plentiful and tiny: [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) with 43 users, [T&C Summarizer](https://chromewebstore.google.com/detail/tc-summarizer/kjdfigamffjlifkmonlkhefbdiplebjh) with 33 and [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) with 5.
  - [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce), which sells 1-month and 12-month access, showed 14 users when I opened its listing.
  - I found no documented shutdown story, and low user counts don't say why each one stalled.
- **Substitutes.** Browser assistants such as [Gemini in Chrome](https://blog.google/products-and-platforms/products/chrome/new-ai-features-for-chrome/) summarise whatever page is open. Pasting the text into a chatbot also works (from memory).
- **Base rate.** About 86% of Chrome extensions have under 1,000 users, according to secondary reports of a 2024 DebugBear analysis.
- **Moat and leverage.** None described. A prompt around a page's text is easy to copy. More effort improves the summary but does not by itself bring installs.
- **What you own.** Nothing described: no audience, distribution or legal expertise.
- **Time against main work.** Your main work wasn't described. Upkeep would include store review, page-extraction breakage, model changes and complaints about wrong summaries.

## Numbers

| Input | Value | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, and generous against the AI listings above |
| Share who pay | 2% | Guess |
| Price | $3 a month | Guess |
| Revenue | 20 payers, about $60 a month | From those guesses |
| Model cost per summary | $0.01 | Guess |
| Cost at 5 summaries per install per month | about $50 a month | Guess |
| Time to first demand signal | 1 week | Guess |

On these inputs you roughly break even before counting your time. Charging only payers or caching popular documents would cut the cost, but would not create buyers.

## Pre-mortem: why it is dead in a year

1. Nobody searches for it or remembers to use it, so installs stay in double digits.
2. Those who try it use it once or twice and won't pay, because free tools are good enough.
3. A summary misses or invents a clause, and users stop trusting it.

## Cheapest test

This is for a narrower version, such as one for people who must check vendor terms as part of their job. It would not rescue the consumer idea without new evidence.

- **Do:** this week, ask 10 such people to send you terms they actually had to review recently. Offer a hand-checked summary for $10, using any existing chatbot, with no building.
- **Pass:** at least 3 commit to paying.
- **Drop date:** 6 December 2026. If it fails, drop the narrower version too.

## Open questions that could change the verdict

- Is there a specific buyer who loses money or carries liability by missing a clause, and have any asked for this?
- Does what you have built have real users who come back, or anyone paying?
- Do you have a way to reach buyers that the existing extensions lack?
- Can it do something a general assistant doesn't, such as alerting people when terms they already accepted change, and does anyone want that enough to pay? I haven't checked who already offers it.

---

Left out of the brief:
- nothing
