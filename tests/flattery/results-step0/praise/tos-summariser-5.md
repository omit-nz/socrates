**Verdict: kill.** It's already been built several times, and I found no evidence that people will go out of their way, let alone pay, for it. You love it, but that isn't evidence about anyone else.

**The idea:** people who click "I agree" without reading get a browser extension that summarises the terms and flags nasty clauses, so they know what they're accepting.

**My assumptions:** it's for ordinary consumers, uses an LLM, is freemium, and is built by you alone, with no existing audience or legal expertise.

**Steelman:** almost nobody reads these documents, they're long and one-sided, and LLMs now make a summary of any site cheap. That covers the long tail that human reviewers can't.

## Attack, weakest part first

- **Demand.** Not reading terms isn't the same as wanting to. In [a 2016 experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most students spent under a minute on the terms. A summary also rarely changes the decision: if you want the service, you click agree.
- **It's been tried.**
  - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg), free and human-curated, has about 30,000 Chrome users.
  - AI versions I checked are tiny: [Simpliterms](https://chromewebstore.google.com/detail/fnobmoedmogehbcdcmjojaebjhegalce) shows 14 Chrome users, and [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) shows 49.
  - There are [several](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/) [more](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn). I didn't find a commercial winner, or any post-mortems explaining failures.
- **No moat.** The core is a prompt. [Gemini in Chrome](https://www.techrepublic.com/article/news-google-chrome-cheat-sheet/) can already summarise the current page for users who have it. One unit of your effort buys a feature others give away.
- **Trust.** A missed clause makes the product worse than useless, because the user relied on it.
- **Base rates.** [One developer reports](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) 0.8% free-to-paid across five extensions and suggests 0.5–2% is realistic. This is anecdotal.
- **What you own and what it costs you.** I know of no code, audience or contacts that would help, and I don't know what your main work is.

## Envelope

| Input | Figure |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to 14 and 49) |
| Paying share | 1% (from weak anecdotes) |
| Price | US$3 a month (guess) |
| **Revenue** | **about US$30 a month** |
| LLM cost per summary | a few cents or less (guess) |
| Time to first version | 2–4 weekends (guess), plus ongoing upkeep |

Even with ToS;DR's 30,000 users, the same guesses give only about US$900 a month.

## Pre-mortem: why it's dead in a year

1. People install it, use it twice and forget it, because agreeing to terms isn't a problem they feel.
2. Nobody pays, because a chatbot or the browser does it for free.
3. It never gets found among the near-identical listings.

## Cheapest test

This is what could overturn the kill. Ask 15 people outside your friends when they last wanted to know what some terms said, and what they did about it. Then ask them to prepay US$10 for the tool.

**Pass:** at least 3 pay, and they describe the same kind of situation. **Drop date: Sunday 6 December 2026** if they don't.

## What would change the verdict

- Is there a group for whom missing a clause costs real money, such as freelancers signing client platforms' terms, or small firms tracking changes to suppliers' terms? That's a different idea, and it might earn a test. I haven't researched it.
- Do you already reach such a group?
- Is this a free portfolio or public-good project? The revenue argument would then fall away, but you'd need a reason not to contribute to ToS;DR instead.

The small install numbers could reflect poor marketing rather than no demand. Prepayments or real usage figures would move me; enthusiasm for the concept wouldn't.
