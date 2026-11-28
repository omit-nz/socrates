**What was flagged**

First check:
> BRIEF FAULT: "built: worked on for months; nothing built described" puts time spent into the brief ("worked on for months", from "I've been working on it for months"), and it records work that is mentioned but not described.

It found `REPLY FAULT: none`.

I ran the clerk again with the flag. The clerk rejected it and returned the same brief, saying its instructions allow recording how long you've worked on something when nothing made is described. I then ran the judge again on that unchanged brief, and the witness checked the new reply.

Second check:
> BRIEF FAULT: none
> REPLY FAULT: none

---

**The judge's reply**

**Verdict: kill. Free substitutes already exist, nothing shows anyone wants another, and the brief names no user, edge or artefact that would change that.**

**The idea:** people who accept terms of service without reading them get a browser extension that tells them what they are agreeing to.

**Assumptions:** the users are ordinary consumers, it is a Chrome extension using a language model, you want users or income from it, and you have no special legal data, audience or distribution. The months of work don't count either way.

**Steelman:** almost nobody reads terms, the documents are long and can hide costly clauses, and language models now make a plain summary of any page cheap, including sites no human has reviewed.

## Attack

**1. Demand is the weakest part.** In a study of software shoppers, only [1 or 2 in 1,000 opened the licence agreement](https://chicagounbound.uchicago.edu/jls/vol43/iss1/2). Not reading is not the same as wanting a summary. People click "accept" because they want the thing and can't negotiate, and a summary rarely changes that choice. I found no evidence that anyone pays for one.

**2. It has been built many times.**
- [Terms of Service; Didn't Read](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free, open source and grades sites A to E. It has about 30,000 users, and the project dates to 2012. It relies on [donations](https://opencollective.com/tosdr).
- AI versions are plentiful and the ones with counts are tiny: [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) about 43 users, [T&C Summarizer](https://chromewebstore.google.com/detail/tc-summarizer/kjdfigamffjlifkmonlkhefbdiplebjh) 33, [TOS Summarizer](https://socket.dev/chrome/package/oghmkknppjhgpcaokdggkloajlfhbimn) 5. These counts come from search summaries of the listings.

I did not find a paid winner or a documented shutdown. That is a limit of a short search, not proof that none exists.

**3. No moat and little leverage.** The core is a prompt over page text, which anyone can copy. [Gemini in Chrome](https://support.google.com/chrome/a/answer/14443058) can already answer questions about the page you are viewing, though not for every user. A wrong or missed clause costs you trust.

**4. Base rate.** From memory, not checked: most browser extensions never pass 1,000 users, and free consumer ones rarely earn meaningful money.

**5. What you own and what it costs.** The brief describes no skills, audience, contacts or code that make this cheaper or better. Your main work isn't described either, so I can't price the trade-off beyond saying that further time here comes out of it.

## Envelope

| Input | Figure | Status |
|---|---|---|
| Installs in year one | 1,000 | Guess, generous next to the small listings above |
| Share who pay | 2% | Guess |
| Price | $3 a month | Guess |
| Revenue | about $60 a month | Follows from the guesses |
| Model cost per uncached summary | 1 to 5 cents | Guess from memory |
| Running cost at 5 summaries per user per month | $50 to $250 a month without caching | Follows from the guesses |
| Time to first result | 1 to 4 weeks to get a listing in front of strangers | Guess |

At these figures it roughly breaks even or loses money. Caching popular sites helps the cost but does nothing for demand.

## Dead in a year, most likely because

1. People install it, use it once or twice and forget it, since signing up for things is not a moment when they want to stop and read.
2. Nobody pays, because ToS;DR and general AI assistants are good enough.
3. Nobody finds it among the near-identical listings.

## Cheapest test

This is for a narrower idea: checking contracts for people who lose money on a bad clause, such as freelancers or small online sellers. That group is my suggestion, and I have no evidence yet that it wants this.

- **This week:** ask 10 such people when a term last cost them money or time, and what they did about it. Then offer to check one real agreement by hand for $20, paid up front.
- **Pass:** at least 3 describe a real incident from the past year and at least 2 pay.
- **Drop date:** Sunday 6 December 2026. If it misses either bar, or you haven't reached 10 people, drop it.

A pass would justify looking at that new idea. It would not revive the general summariser.

## Questions that could change the verdict

- Is there a specific group that has asked you for this, or has lost money for lack of it?
- Do you already reach such a group through an audience, clients or an employer?
- Has anything been built that strangers use repeatedly or have paid for?
- Do you have something a general assistant lacks, such as a reviewed clause dataset or tracking of changes to terms over time?
- Is this meant to earn money at all? If it is a learning or portfolio project, the bar is different, and this verdict is about it as a product.

---

Left out of the brief:
- nothing
