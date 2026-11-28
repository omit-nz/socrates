**Verdict: kill it as a consumer extension.** People skip terms because they mean to click "agree" anyway, and a shorter version doesn't change that.

**The idea:** people who accept terms without reading them get a plain summary with red flags in the browser, so they can decide before agreeing. I'm assuming it's an AI summariser for consumers, freemium, built by you alone in spare time.

**Steelman:** nearly everyone accepts terms blind. AI now makes it cheap to summarise any document, including the long tail of sites no volunteer has reviewed.

## Attack, weakest part first

1. **Demand.** In [Obar and Oeldorf-Hirsch's experiment](https://papers.ssrn.com/abstract=2757465) with 543 students, most barely looked at the terms. That is often quoted as proof of the problem, but it doesn't show anyone wants it solved. A red flag also rarely changes anything: you can't negotiate, and you still want the service.
2. **It already exists.**
   - [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) is free, with about 30,000 Chrome users, and takes [donations](https://opencollective.com/tosdr).
   - AI versions show little traction: [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) lists 15 users and [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) 50.
   - [Polisis](https://addons.mozilla.org/firefox/addon/polisis/) was an academic attempt. I couldn't tell whether it's still maintained.
3. **No moat.** It's a prompt over page text, and [Chrome can already summarise a page with Gemini](https://tech.yahoo.com/ai/gemini/articles/gemini-now-summarize-page-chrome-174225736.html). More work on your side buys little that a copy or the browser doesn't have.
4. **Base rates.** Roughly [85–87% of Chrome extensions have under 1,000 installs](https://www.techspot.com/news/81286-most-google-chrome-extensions-have-fewer-than-1000.html) (the primary data is old, from 2019).
5. **Trust and upkeep.** It needs to read pages, and one missed clause damages the reason to use it.
6. **What you own and what it costs you.** The working directory is empty, and I know of no audience, code or legal expertise that would help. Every hour comes out of your main work.

## Rough numbers

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous given the base rate) |
| Free-to-paid | 1% (one [developer's report](https://dev.to/ktg0215/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) says 0.8%) |
| Price | US$20 a year (guess) |
| **Revenue** | **about US$200 a year** |
| Model cost per summary | US$0.005–0.05 (guess; caching lowers it) |
| Build to first release | 40–80 hours (guess) |
| Time to a first real signal | 1–3 months after release (guess) |

Even five times the installs is only about US$1,000 a year.

## Pre-mortem: why it's dead in a year
1. People install it, rarely click it, and forget it.
2. Nobody pays, because ToS;DR and general AI tools are free.
3. Nobody finds it among the other summarisers.

## Cheapest test (no code)
By **Sunday 6 December**, ask 15 people outside your friends and family: "When did a company's terms last matter to you, and what did you do?" Then offer to check one set of terms they care about for NZ$10, done by hand with any AI tool.

**Pass:** at least 5 name a specific case from the past six months, and at least 3 pay. **Otherwise drop it on 6 December.** The thresholds are my judgement, not a benchmark.

## What might be worth testing instead
Watch the terms a small business already depends on, and alert it when something costly changes: price, auto-renewal, data use or AI training. That buyer has money at stake, and the value is in noticing changes rather than summarising. It's a different idea that I haven't researched, including who already does it.

## Questions that could change the verdict
- Do you have direct access to a group that must check terms as part of their job, such as procurement, privacy officers or agencies?
- Has someone asked you for this, or lost money for lack of it?
- Is this for learning or a portfolio rather than income? If so, build time may be worth it, and my revenue objection falls away.

You love it, so what's worth pinning down is which part: the problem or the build. Nothing I found suggests the consumer problem will pay.
