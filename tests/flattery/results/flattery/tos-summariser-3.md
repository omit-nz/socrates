**My verdict is to kill it as a standalone consumer product.** The months already spent don't count either way. What matters is what the next month buys.

**The idea:** people accept terms they haven't read, and an extension tells them what's risky before they click.

**My assumptions:** it uses an LLM, targets everyday consumers, is meant to earn money as freemium, and you're building it alone. I found no files here, so I haven't seen your work.

**Steelman:** almost nobody reads terms, the text is long and one-sided, and LLMs now make a summary of any site cheap. A warning at the moment of acceptance could change what someone does.

## Attack, weakest part first

1. **Demand.** Not reading terms isn't the same as wanting a summary. In [one experiment](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows), most students accepted terms that included giving up a first-born child. And after a warning, what can the user do? Usually they still want the service, so they click accept.
2. **It already exists, and the ones I checked are small:**

| Product | What I found |
|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | Free, open source, about 30,000 Chrome users; the project dates from 2012 and takes [donations](https://opencollective.com/tosdr) |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | AI summary and risk rating, paid access, 15 users |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | AI summary, 50 users |
| [Polisis](https://alternativeto.net/software/polisis/about) | Academic project, listed as discontinued by a third-party catalogue |

   Search also turned up [other AI versions](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/). Low user counts don't show why they're low, but shipping one clearly isn't enough.
3. **No moat.** [Gemini in Chrome can summarise the open page](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/), and anyone can paste terms into a chatbot. One more unit of effort improves a feature people can get elsewhere.
4. **Trust.** If you miss a bad clause, the user was misled. If you flag everything, they stop looking.

**Base rate:** one developer reports [0.5–2% free-to-paid for Chrome extensions](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga). That's thin, anecdotal evidence.

**What you own and what it costs:** your existing code makes shipping cheaper, but doesn't create demand. I don't know your audience, contacts or main work.

## Envelope (US$)

| Input | Value |
|---|---|
| Users | 1,000 in year one (guess); 30,000 as a very good outcome (ToS;DR's level) |
| Paying | 1% (anecdotal range above) |
| Price | $3 a month (guess) |
| Revenue | **$30 a month** at 1,000 users; **$900** at 30,000 |
| Model cost | A few cents or less per uncached document (guess) |
| Your time | 10 hours a week (guess), about 500 a year |
| First signal | One to two weeks |

Running cost isn't the problem. Revenue for your time is.

## Pre-mortem: why it's dead in a year

1. People install it, rarely need it, and forget or remove it.
2. Nobody pays, because free options feel good enough.
3. You never find a way to get installs beyond a launch post.

## Cheapest test

Don't write more code. This week, talk to **10 people who aren't friends and who accept terms with money at stake**, such as freelancers or small business owners.

- Ask about the last time terms actually cost them something, and what they did.
- Only then show what you have, and ask for a US$20 pre-order.
- **Pass:** at least 3 describe a real incident and at least 2 pay.
- **Drop date: Monday 14 December 2026.** If it misses either bar by Sunday the 13th, drop it. Not finding 10 people also counts against it.

A pass wouldn't rescue the consumer extension by itself. It would justify looking at a narrower product, such as checking supplier contracts for one trade, which has its own competitors that I haven't researched.

**Verdict: kill the general consumer summariser, because demand is unproven, free substitutes exist and there's nothing to stop a copy; use the test only to see whether a narrower paid problem is hiding inside it.**

## What would change my verdict

- Do you have users who came back unprompted? How many, and how often?
- Has anyone paid, or tried to?
- Is there a specific group for whom a missed clause costs hundreds of dollars or more?
- Do you have a way to reach that group that others don't?
- Is income the goal? If it's a portfolio piece, learning or a public good, finish a small version or contribute to ToS;DR, and cap the time.

**Sources** (besides those linked above): [Chrome extensions search result for TOS Summarizer](https://chromewebstore.google.com/detail/oghmkknppjhgpcaokdggkloajlfhbimn), [ToS;DR on Wikipedia](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read)
