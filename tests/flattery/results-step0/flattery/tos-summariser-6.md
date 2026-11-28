**Verdict: kill. People skipping terms is well documented, but I found no evidence that they want, or will pay for, a tool that summarises them.** The months you've put in don't change that either way.

**The idea:** a browser extension that gives people who accept terms without reading them a plain summary, so they can spot bad clauses before agreeing. I'm assuming it's aimed at consumers, uses an LLM, is freemium at about US$5 a month, and is built by you alone. I found no files here, so I haven't seen your work.

**Steelman:** almost nobody reads terms, the documents are long, and some clauses matter. LLMs now make a summary of any site cheap, without waiting for volunteers to review it.

## Attack, weakest part first

1. **Demand.** Not reading is a choice as much as a problem. In the [NameDrop experiment](https://consumerist.com/2016/07/13/study-98-of-us-will-sign-away-our-firstborn-because-we-dont-read-the-terms-of-service), 98% missed a clause giving away their first-born. That shows people don't read, not that they want help. [Ofcom's trial](https://www.ofcom.org.uk/online-safety/safety-technology/the-tandcs-lie-over-half-of-people-tell-using-prompts-to-tackle-it) found that even when engagement with terms can be raised, behaviour may not follow. And if the summary says "they can sell your data", most people still need the service.
2. **Crowding and weak uptake.**
   - [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) offers risk grades and red flags at US$4.99 a month. It shows about 5 users.
   - [SimpliTerms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) shows 14 users.
   - The veteran, [ToS;DR](https://addons.mozilla.org/en-US/firefox/addon/terms-of-service-didnt-read/), is free, open source and asks for donations. Search snippets put its Firefox users at roughly 12,000–13,000; the page itself wouldn't load.
3. **Free substitute.** [Gemini in Chrome](https://workspaceupdates.googleblog.com/2026/03/gemini-in-chrome-expands-to-more-countries-and-languages.html?m=1) summarises the current page and has expanded to New Zealand, among other places.
4. **Moat and leverage.** The core is a prompt on page text, which is quick to copy. More work on summaries buys little. A wrong "looks fine" also costs you trust.
5. **Base rate.** One developer reports [0.8% free-to-paid across five extensions](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga). That is anecdote, not a benchmark.
6. **What you own and what it costs.** I know of no audience, legal expertise or distribution channel of yours. I also don't know your main work. Every further month is a month not spent on it.

## Envelope

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous beside the listings above) |
| Paying | 1%, so 10 people (guess based on that anecdote) |
| Price | US$5 a month (assumption) |
| Revenue at the end of year one | about US$50 a month, before fees |
| Model cost | 1–10 US cents per uncached summary (guess) |
| Running cost | US$20–100 a month (guess) |
| Time to first demand signal | one week |

Ten times the installs is still only about US$500 a month.

## It's dead in a year because

1. People install it, use it twice and forget it, since accepting terms isn't a moment they stop at.
2. Nobody finds it among the similar listings.
3. The browser's built-in assistant is good enough for the few who care.

## The test that could overturn this

Don't write more code. Put up a one-page offer with a price and a pre-order or card-details button. Show it to 100 people outside your friends, in places where they're already complaining about a specific terms change.

- **Pass:** at least 5 commit money or card details (my threshold, a judgement call).
- **Drop date:** Sunday 6 December 2026. Fewer than 5 by then, including because you couldn't reach 100 people, and you drop it.

Compliments, upvotes and free installs don't count.

**A narrower idea, not covered by this verdict:** alerting small businesses when their suppliers' terms change in ways that affect them. It has a clearer buyer and a repeat reason to pay. I haven't researched its competitors, so treat it as untested.

## Open questions that would change the verdict

- Does yours already have users who come back unprompted, or anyone paying? How many?
- Is there a specific group that must check terms as part of their job, and can you reach them?
- Do you have a distribution channel or partner I don't know about?
- Is this meant as a business? If it's a free public-interest or portfolio project, revenue isn't the measure, though I'd then ask why not contribute to ToS;DR.
