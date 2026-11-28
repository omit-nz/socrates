**Verdict: kill the consumer version.** People rarely want this at the moment it would help, free tools already do it, and I found no sign that anyone will pay.

**The idea:** people who click "I agree" without reading get a browser extension that gives them a plain summary and flags risky clauses, so they can decide before accepting.

**My assumptions:** it uses an LLM, targets ordinary consumers, is freemium, and you'd build it solo alongside other work.

**Best case for it:** hardly anyone reads terms, some clauses do cost people money or rights, and LLMs now make a decent summary cheap. A warning at the right moment could change a decision.

## The attack

**1. Demand (weakest).** Studies show people [don't read terms](https://www.npr.org/2016/08/23/491024846/do-you-read-terms-of-service-contracts-not-many-do-research-shows). That doesn't show they want a summary. My inference is that at "I agree" they want to get into the product, and a red flag rarely changes that because they can't negotiate.

**2. Free substitutes.** [Chrome has Gemini page summaries built in](https://www.google.com/chrome/ai-innovations/) for eligible users, and [third-party guides](https://chromestory.com/2026/10/gemini-in-chrome-ai-features-guide/) say summarising is free. Anyone who cares can also paste the text into a chatbot.

**3. Others have tried.**

| Product | Users | Note |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 | Free, the project [dates from 2012](https://en.wikipedia.org/wiki/Terms_of_Service;_Didn%27t_Read), takes [donations](https://opencollective.com/tosdr) |
| [Terms Summarizer](https://chromewebstore.google.com/detail/terms-summarizer/lcojnohffhdpnhijdbgengkpkmbmienl) | 50 | AI summaries and risk flags |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | 15 | Has paid access |
| [ToS Summarizer AI](https://addons.mozilla.org/firefox/addon/tos-summarizer-ai/) | 2 | Bring your own API key |

There are more besides these. I found no documented shutdowns, only tools with very few users.

**4. Base rate.** One developer's [anecdote across five extensions](https://dev.to/ktg0215/monetizing-chrome-extensions-with-freemium-real-numbers-from-7-paid-extensions-5cj) puts free-to-paid at 0.8%. I found no large study.

**5. Moat and leverage.** A prompt around someone else's model can be copied quickly. A shared, human-checked database would be harder to copy, but ToS;DR already has that approach.

**6. What you own, and time.** Your working folder is empty and I know of no audience, legal skill or code that would help. Every week on this comes out of your main work.

## Rough numbers (US$)

| Input | Value |
|---|---|
| Installs in year one | 1,000 (guess, and generous next to 2–50 above) |
| Paying share | 1% (from the anecdote) |
| Price | $2 a month (guess) |
| **Revenue** | **about $240 a year** |
| Same sum at 30,000 installs | about $7,200 a year |
| Model cost | cents or less per summary (guess, from memory) |
| Build | 1–2 weeks, plus upkeep (guess) |
| First real usage data | 4–8 weeks (guess) |

## Pre-mortem: it's dead in a year because

1. People installed it, used it once or twice and forgot it.
2. The browser or chatbot they already had was good enough.
3. It missed or invented a clause, or flagged everything as risky, and people stopped trusting it.

## Cheapest test (no code)

- **Interviews:** ask 15 people outside your friends when terms last mattered to them and what they did. Don't pitch first.
- **Payment:** then offer a year for $20, paid up front. Take a firm commitment only, not "I'd use that".
- **Substitute:** run five real terms through a free chatbot and note what it misses that your product would catch.

**Pass:** at least 3 people describe a real occasion in the past six months, at least 3 commit to paying, and you find a gap the chatbot can't close with a better question. **Drop date: Sunday 6 December 2026** if any of the three fails.

## Questions that could change the verdict

- **Is there a buyer with money at stake?** A small business or freelancer checking supplier or platform terms, or wanting alerts when those terms change, has a stronger reason to pay. That is a different idea, and I haven't researched its competitors.
- **Do you already reach such a group?** An audience or client base with this pain would change the install numbers most.
- **Is this for money at all?** As a weekend learning project or a free public good it's fine, though contributing to ToS;DR may do more.
