**Verdict: kill.** Free options already exist, the newer paid ones I checked have almost no users, and I found nothing showing people will pay.

**The idea:** people agree to terms they haven't read, and a browser extension would summarise them so they can spot bad clauses before accepting.

**My assumptions:** it's for ordinary consumers, uses an LLM, is freemium at about US$5 a month, and you're building it solo alongside other work. I also assume you have no existing audience or legal expertise for it.

**Steelman:** almost nobody reads terms, some hide real costs (auto-renewal, forced arbitration, broad data use), and LLMs now make summarising any page cheap.

## Attack, weakest first

**1. Wanting it.** Skipping the terms is a choice, not just a reading problem. In an [experiment with 543 students](https://papers.ssrn.com/abstract=2757465), 74% skipped the privacy policy and 98% missed planted "gotcha" clauses. A summary is still something to read, at the moment someone wants to click past. It also rarely changes anything, because you can't negotiate with the site. This is my inference; the study didn't test summaries.

**2. Who has tried it** (store figures checked today):

| Product | Users | Note |
|---|---|---|
| [ToS;DR](https://chromewebstore.google.com/detail/terms-of-service-didn%E2%80%99t-r/hjdoplcnndgiblooccencgcggcoihigg) | about 30,000 | Free, open source, going since 2012, [donation-supported](https://opencollective.com/tosdr) |
| [Simpliterms](https://chromewebstore.google.com/detail/simpliterms/fnobmoedmogehbcdcmjojaebjhegalce) | 14 | Paid access |
| [TermsDigest](https://chromewebstore.google.com/detail/termsdigest/elkhddigpcopldfijeaedkehfacdegeh) | 7 | In-app purchases |
| [Clear Terms](https://chromewebstore.google.com/detail/clear-terms-ai-analyzer-f/lbcemndhgjkmmijmbmomdkpipaelfaak) | 6 | Credit packs |
| [TOS Summarizer](https://chromewebstore.google.com/detail/tos-summarizer/oghmkknppjhgpcaokdggkloajlfhbimn) | 5 | $4.99 a month |

[Polisis](https://alternativeto.net/software/polisis/about), an earlier AI privacy-policy summariser, is listed as discontinued.

**3. Moat:** none. A prompt over page text is easy to copy, and [Gemini in Chrome](https://workspaceupdates.googleblog.com/2026/03/gemini-in-chrome-expands-to-more-countries-and-languages.html?m=1) can already be asked about the page you're on, including in New Zealand. One unit of effort buys a feature people can get free.

**4. Base rates:** I found no reliable one for this category. One developer's [self-reported figures](https://dev.to/_350df62777eb55e1/real-numbers-freemium-chrome-extension-monetization-after-6-months-5hga) across five extensions show 0.8% of free users paying.

**5. Trust and time:** one missed or invented clause destroys the point of the tool. Store support and accuracy checks would keep taking time from your main work.

## Envelope

| Input | Figure | Status |
|---|---|---|
| Users after a year | 1,000 | Guess, and generous next to the 5–14 above |
| Paying share | 0.8% | One small self-reported sample |
| Price | $4.99 a month | Competitor's list price |
| **Revenue** | **8 payers, about $40 a month** | |
| At 30,000 users (ToS;DR's size) | about $1,200 a month before costs | Very optimistic |
| Model cost per long document | 2–5 cents | Guess; caching lowers it |
| Time to a prototype | 1–3 weekends | Guess |
| Time to know if people pay | 3–6 months | Guess |

## Pre-mortem: dead in a year because

1. Nobody installs it, since the problem doesn't hurt until after the damage.
2. Those who do install it use it twice, then ignore it or ask their browser's assistant.
3. Too few pay to justify upkeep.

## Cheapest test

This is only worth running if you want to challenge the verdict. Find 10 people who were stung by a term in the past year (a renewal, refund or cancellation trap). Ask what it cost, what they did afterwards, and whether they'd prepay $20 for a warning tool.

**Drop date: Sunday 6 December 2026.** Drop it unless at least 3 of the 10 actually pay. Compliments and "I'd use that" don't count. If you can't find 10 such people, that also fails.

A narrower version, such as warnings about cancellation traps at checkout or contract review for freelancers, might earn its own test. Those are different ideas, and I haven't researched either.

## Open questions that could change the verdict

- Is there a buyer with money at stake, such as small businesses accepting supplier terms, rather than consumers?
- Do you have an audience or distribution channel those tiny competitors lack?
- Do you have legal expertise or checked data that would make your warnings more trustworthy than a general assistant's?
- Is this meant as a free learning or portfolio project? The commercial case would still be dead, but you'd be judging it by a different goal.
